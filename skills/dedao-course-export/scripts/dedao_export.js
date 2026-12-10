// 得到课程 -> 通过 article_list 接口(游标翻页)拿全量讲次 enid，再逐条抓正文存 MD
// 用法: node dedao_api_extract.js <startUrl> <outDir> <courseName> [profileDir|maxCount ...]
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');
const LOG_FILE = path.join(__dirname, 'dedao_api.log');
function log(m){ fs.appendFileSync(LOG_FILE, `[${new Date().toISOString()}] ${m}\n`); }
function sanitize(t){
  return (t||'').replace(/:/g,'：').replace(/\?/g,'？').replace(/[\\/*"<>|]/g,'_').replace(/\s+/g,' ').trim().slice(0,120);
}
async function waitContent(page){
  try{ await page.waitForLoadState('domcontentloaded',{timeout:10000}); }catch(e){}
  await page.waitForTimeout(700);
}
async function extractMarkdown(page){
  return await page.evaluate(async ()=>{
    const delay=(ms)=>new Promise(r=>setTimeout(r,ms));
    // 等待正文容器渲染（SPA 懒加载），最多 ~6s
    let best=null;
    for(let i=0;i<12;i++){
      best=document.querySelector('.article-body');
      if(best && (best.innerText||'').trim().length>300) break;
      await delay(500);
    }
    window.scrollTo(0,document.body.scrollHeight); await delay(250);
    window.scrollTo(0,0); await delay(150);
    if(!best){
      let bestScore=0;
      for(const el of document.querySelectorAll('div,article,section')){
        const t=(el.innerText||'').trim(); if(t.length<500) continue;
        const ps=el.querySelectorAll('p').length; if(ps<5) continue;
        const score=Math.min(t.length,20000)+ps*50;
        const noise=/展开目录|回顶部|知识城邦|得到大脑|用户留言|联系我们|客服电话|京ICP|优视米|版权|出版物经营/.test(t);
        if(score>bestScore && !noise){ bestScore=score; best=el; }
      }
    }
    if(!best) return {ok:false,reason:'NO_CONTENT_NODE'};
    const mdParts=[];
    const walk=(node)=>{ for(const child of node.children){ const tag=child.tagName.toLowerCase();
      if(/^h[1-6]$/.test(tag)){ const lv=Math.min(parseInt(tag[1]),4); mdParts.push('\n'+'#'.repeat(lv)+' '+(child.innerText||'').trim()+'\n'); }
      else if(tag==='p'){ const t=(child.innerText||'').trim(); if(t) mdParts.push(t+'\n'); }
      else if(tag==='li'){ const t=(child.innerText||'').trim(); if(t) mdParts.push('- '+t); }
      else if(tag==='blockquote'){ const t=(child.innerText||'').trim(); if(t) mdParts.push('> '+t.replace(/\n/g,'\n> ')+'\n'); }
      else if(tag==='img'){}
      else if(tag==='br'){ continue; }
      else if(child.children.length===0){ const t=(child.innerText||'').trim(); if(t&&t.length>1) mdParts.push(t+'\n'); }
      else { const st=getComputedStyle(child); if(st.display==='none'||st.visibility==='hidden') continue; walk(child); }
    } };
    walk(best);
    return {ok:true, text:mdParts.join('\n').replace(/\n{3,}/g,'\n\n').trim()};
  });
}
async function collectEnids(page, token, detailId){
  const items = await page.evaluate(async (arg)=>{
    const { token, detailId } = arg;
    const u='https://www.dedao.cn/api/pc/bauhinia/pc/class/purchase/article_list';
    const h={'content-type':'application/json','accept':'application/json, text/plain, */*','xi-csrf-token':token,'xi-dt':'web'};
    let maxId=0, all=[];
    for(let p=0;p<200;p++){
      const body=JSON.stringify({count:30,detail_id:detailId,is_unlearn:false,max_id:maxId,reverse:false});
      const r=await fetch(u,{method:'POST',headers:h,body,credentials:'include'});
      const j=await r.json();
      const list=(j.c&&j.c.article_list)||[];
      if(!list.length) break;
      for(const it of list) all.push(it);
      maxId=list[list.length-1].id;
      if(list.length<30) break;
    }
    return all;
  }, { token, detailId });
  const map=new Map();
  for(const it of items){ if(it.enid && !map.has(it.enid)) map.set(it.enid,it); }
  return [...map.values()].sort((a,b)=>(a.order_num||0)-(b.order_num||0));
}
async function main(){
  const args=process.argv.slice(2);
  const url=args[0], outDir=args[1], courseName=args[2];
  let profileDir=null, maxCount=9999;
  for(const a of args.slice(3)){
    if(/[\\/]/.test(a) || /profile/i.test(a)) profileDir=a;
    else { const n=parseInt(a,10); if(!isNaN(n)) maxCount=n; }
  }
  const PROFILE_DIR = profileDir ? path.resolve(profileDir) : path.join(__dirname, 'dedao-profile');
  fs.mkdirSync(outDir,{recursive:true});
  const context=await chromium.launchPersistentContext(PROFILE_DIR,{channel:'chrome',headless:false,viewport:{width:1280,height:900},args:['--disable-blink-features=AutomationControlled']});
  const page=context.pages()[0]||await context.newPage();
  // 抓取 xi-csrf-token(优先从 cookie) + detail_id(从 article_list 请求体)
  let token=null, detailId=null;
  const cap=(req)=>{ const u=req.url(); if(/article_list/.test(u)){ const hh=req.headers(); if(!token && hh['xi-csrf-token']) token=hh['xi-csrf-token']; try{ const pd=req.postData(); const b=JSON.parse(pd||'{}'); if(!detailId && b.detail_id) detailId=b.detail_id; }catch(e){} } };
  page.on('request', cap);
  await page.goto(url,{waitUntil:'networkidle',timeout:30000}).catch(()=>{});
  await page.waitForTimeout(2000);
  // 轮询直到拿到 detail_id（纯页面加载就会触发 article_list）
  const t0=Date.now();
  while((!token||!detailId) && Date.now()-t0<12000){ await page.waitForTimeout(300); }
  // token 兜底：从 cookie 读取 csrfToken
  if(!token){
    try{ const cs=await context.cookies(); const c=cs.find(x=>x.name==='csrfToken'); if(c) token=c.value; }catch(e){}
  }
  // detail_id 兜底：触发目录
  if(!detailId){
    await page.evaluate(()=>{ for(const el of Array.from(document.querySelectorAll('div,span,a,button,li'))){ const t=(el.innerText||'').trim(); if(t==='展开目录'||t==='目录'){ el.click(); return; } } });
    const t1=Date.now();
    while(!detailId && Date.now()-t1<6000){ await page.waitForTimeout(300); }
  }
  page.off('request', cap);
  log(`captured token=${token?'yes':'no'} detailId=${detailId}`);
  if(!detailId){ log('FATAL no detail_id, cannot list lectures'); await context.close(); process.exit(1); }
  if(!token){ log('FATAL no csrf token'); await context.close(); process.exit(1); }
  const items=await collectEnids(page, token, detailId);
  log(`season ${courseName}: collected ${items.length} lectures`);
  let saved=0,skipped=0,fail=0,count=0;
  const limit=Math.min(items.length,maxCount);
  for(let i=0;i<limit;i++){
    count++;
    const it=items[i];
    const title=sanitize(it.title||'');
    const outPath=path.join(outDir,title+'.md');
    if(fs.existsSync(outPath)){ log(`#${i} SKIP ${title}`); skipped++; continue; }
    try{
      await page.goto('https://www.dedao.cn/course/article?id='+it.enid,{waitUntil:'domcontentloaded',timeout:60000});
      await waitContent(page);
      const res=await extractMarkdown(page);
      if(!res.ok){
        const raw=await page.title(); const t2=sanitize(raw.replace(/ - 得到APP$/,''));
        const op2=path.join(outDir,t2+'.md');
        if(!fs.existsSync(op2)){ fs.writeFileSync(op2,`# ${t2}\n\n> 来源：得到APP《${courseName}》\n\n（正文提取失败，可能为音频/图示讲次）\n`,'utf8'); }
        log(`FAIL extract #${i} ${title}: ${res.reason}`); fail++;
      } else {
        const src=courseName?`> 来源：得到APP《${courseName}》\n\n`:'';
        fs.writeFileSync(outPath,`# ${title}\n\n${src}${res.text}\n`,'utf8');
        log(`SAVED #${i} ${title} (${res.text.length} chars)`);
        if(res.text.length<300) log('WARN short');
        saved++;
      }
    }catch(e){ log(`FAIL #${i} ${title}: ${e.message}`); fail++; }
  }
  log(`DONE season=${courseName} saved=${saved} skipped=${skipped} fail=${fail} count=${count} totalLectures=${items.length}`);
  await context.close();
}
main().catch(e=>{ log('FATAL '+e.message); process.exit(1); });
