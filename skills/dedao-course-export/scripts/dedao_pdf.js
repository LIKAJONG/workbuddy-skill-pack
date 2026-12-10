// 得到课程文章批量打印为 PDF
// 用法: node dedao_pdf.js inspect <url>   —— 打开页面，截图并探测“下一篇”选择器
//       node dedao_pdf.js run <url> <outDir> [maxCount]  —— 循环打印+下一篇
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');

const PROFILE_DIR = path.join(__dirname, 'dedao-profile');
const LOG_FILE = path.join(__dirname, 'dedao_run.log');
const STATUS_FILE = path.join(__dirname, 'dedao_status.json');

function log(msg) {
  const line = `[${new Date().toISOString()}] ${msg}`;
  fs.appendFileSync(LOG_FILE, line + '\n');
  console.log(line);
}

function sanitize(title) {
  return title
    .replace(/:/g, '：').replace(/\?/g, '？')
    .replace(/[\\/*"<>|]/g, '_')
    .replace(/\s+/g, ' ').trim().slice(0, 120);
}

// 在页面内查找“下一篇”按钮候选
async function findNext(page) {
  return await page.evaluate(() => {
    const results = [];
    const els = document.querySelectorAll('a, button, div, span, li, i');
    for (const el of els) {
      const t = (el.innerText || el.textContent || '').trim();
      const cls = (el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className || '').toString();
      if (!t && !/next/i.test(cls)) continue;
      // 强信号：文案精确等于导航词，或 class 含 next；
      // 注意：侧栏所有按钮（回顶部/上一篇/下一篇/留言）都是 side-button-main，
      // 绝不能只按 class 匹配，否则会点到“回顶部”。
      const exactText = t === '下一篇' || t === '下一讲' || t === '下期' || t === '下一节';
      const isNavCls = /next-btn|\bnext\b/i.test(cls) && !/prev/i.test(cls);
      const strong = (exactText || isNavCls) && t !== '回顶部';
      const weakText = /^(下一篇|下一讲|下期|下一节)\s*[:：]?/.test(t) && t.length < 12 && t !== '回顶部';
      if (strong || weakText) {
        const r = el.getBoundingClientRect();
        const style = getComputedStyle(el);
        if (r.width > 0 && r.height > 0 && style.display !== 'none' && style.visibility !== 'hidden') {
          let disabled = el.getAttribute('disabled') !== null || /disabled/.test(cls);
          results.push({
            text: t.slice(0, 40), cls: cls.slice(0, 80), tag: el.tagName,
            x: Math.round(r.x + r.width / 2), y: Math.round(r.y + r.height / 2),
            disabled, strong
          });
        }
      }
    }
    return results.slice(0, 15);
  });
}

// 打印前确保目录侧栏关闭（面板状态会在站点 localStorage 中持久化，可能默认展开）
async function ensureCatalogClosed(page) {
  try {
    const r = await page.evaluate(() => {
      for (const el of Array.from(document.querySelectorAll('div,span,a,button'))) {
        const t = (el.innerText || '').trim();
        if (t === '收起目录') {
          const rect = el.getBoundingClientRect();
          if (rect.width > 0 && rect.height > 0) { el.click(); return 'closed'; }
        }
      }
      return 'already-closed';
    });
    if (r === 'closed') { log('catalog was open -> closed'); await page.waitForTimeout(1200); }
  } catch (e) { log('ensureCatalogClosed warn: ' + e.message); }
}

async function waitContent(page) {
  try { await page.waitForLoadState('networkidle', { timeout: 15000 }); }
  catch (e) { try { await page.waitForLoadState('load', { timeout: 8000 }); } catch (e2) {} }
  await page.waitForTimeout(2000);
}

// 滚动整页触发懒加载图片
async function scrollFull(page) {
  await page.evaluate(async () => {
    const delay = (ms) => new Promise(r => setTimeout(r, ms));
    const h = window.innerHeight;
    let y = 0;
    const max = document.body.scrollHeight;
    while (y < max) { window.scrollTo(0, y); y += Math.round(h * 0.8); await delay(250); }
    window.scrollTo(0, 0); await delay(400);
  });
  await page.waitForTimeout(1200);
}

async function printPdf(page, outPath) {
  const client = await page.context().newCDPSession(page);
  try {
    await client.send('Emulation.setEmulatedMedia', { media: 'print' });
  } catch (e) { log('setEmulatedMedia warn: ' + e.message); }
  const { data } = await client.send('Page.printToPDF', {
    printBackground: true,
    paperWidth: 8.27, paperHeight: 11.69, // A4
    marginTop: 0.4, marginBottom: 0.4, marginLeft: 0.4, marginRight: 0.4,
    preferCSSPageSize: false
  });
  try { await client.send('Emulation.setEmulatedMedia', { media: 'screen' }); } catch (e) {}
  fs.writeFileSync(outPath, Buffer.from(data, 'base64'));
  await client.detach();
}

async function isLoggedOut(page) {
  try {
    return await page.evaluate(() => {
      const txt = document.body.innerText || '';
      const hasModal = /扫码登录|验证码登录/.test(txt);
      // 顶栏仍有“登录 | 注册”也算未登录
      const topLogin = /登录\s*[|丨]\s*注册/.test(txt);
      return hasModal || topLogin;
    });
  } catch (e) { return false; }
}

async function waitForLogin(page, timeoutMs) {
  const start = Date.now();
  let shotCounter = 0;
  while (Date.now() - start < timeoutMs) {
    if (!(await isLoggedOut(page))) { log('LOGIN OK'); return true; }
    // 每 ~10s 保存一次二维码截图，供用户扫码
    if (shotCounter % 3 === 0) {
      try { await page.screenshot({ path: path.join(__dirname, 'login_qr.png') }); } catch (e) {}
      log('waiting for QR login...');
    }
    shotCounter++;
    await page.waitForTimeout(3000);
  }
  return false;
}

// 展开目录并点击第一讲（回到课程开头）
async function gotoFirstEpisode(page) {
  await page.evaluate(() => {
    const els = Array.from(document.querySelectorAll('div,span,a,button'));
    for (const el of els) {
      const t = (el.innerText || '').trim();
      if (t === '展开目录' || t === '目录') { el.click(); return; }
    }
  });
  await page.waitForTimeout(3500);
  const clicked = await page.evaluate(() => {
    // 目录列表里第一个正常讲次（跳过“发刊词”前的分类标题）
    const els = Array.from(document.querySelectorAll('div,span,a,li'));
    let best = null, bestY = Infinity;
    for (const el of els) {
      const t = (el.innerText || '').trim();
      if (!/^发刊词[：:]/ .test(t)) continue;
      const r = el.getBoundingClientRect();
      if (r.width === 0 || r.height === 0) continue;
      if (r.y < bestY) { bestY = r.y; best = el; }
    }
    if (!best) return 'FIRST_NOT_FOUND';
    best.click();
    return 'clicked: ' + (best.innerText || '').trim().slice(0, 40);
  });
  log('gotoFirstEpisode: ' + clicked);
  await page.waitForTimeout(4000);
  // 关闭目录面板，避免遮挡正文影响打印
  const closed = await page.evaluate(() => {
    const els = Array.from(document.querySelectorAll('div,span,a,button'));
    for (const el of els) {
      const t = (el.innerText || '').trim();
      if (t === '收起目录') { el.click(); return 'closed'; }
    }
    return 'no-close-btn';
  });
  log('catalog close: ' + closed);
  await page.waitForTimeout(1500);
  log('now at: ' + page.url() + ' | ' + (await page.title()));
  return clicked;
}

async function main() {
  const [mode, url, outDir, maxCountArg] = process.argv.slice(2);
  const maxCount = parseInt(maxCountArg || '80', 10);

  const context = await chromium.launchPersistentContext(PROFILE_DIR, {
    channel: 'chrome',
    headless: false,
    viewport: { width: 1280, height: 900 },
    args: ['--disable-blink-features=AutomationControlled']
  });
  const page = context.pages()[0] || await context.newPage();
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await waitContent(page);

  if (mode === 'inspect') {
    const title = await page.title();
    const next = await findNext(page);
    const bodyText = await page.evaluate(() => document.body.innerText.slice(0, 500));
    await page.screenshot({ path: path.join(__dirname, 'dedao_inspect.png'), fullPage: false });
    fs.writeFileSync(STATUS_FILE, JSON.stringify({ title, next, bodyText }, null, 2), 'utf8');
    log('inspect done: ' + title);
    // 不关浏览器，留给 run 模式复用？为简单起见直接关闭
    await context.close();
    return;
  }

  // run 模式
  fs.mkdirSync(outDir, { recursive: true });

  // runfull：先跳回第一讲，再做整条链路遍历
  if (mode === 'runfull') {
    await gotoFirstEpisode(page);
    await waitContent(page);
  }

  // 等待扫码登录（最多 15 分钟）
  if (await isLoggedOut(page)) {
    log('NOT LOGGED IN — waiting for QR scan');
    const ok = await waitForLogin(page, 15 * 60 * 1000);
    if (!ok) { log('LOGIN TIMEOUT — abort'); await context.close(); process.exit(2); }
    await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await waitContent(page);
  }

  // reprint：强制重打当前页（覆盖已有文件），用于修复问题 PDF
  if (mode === 'reprint') {
    const title = sanitize(await page.title());
    const outPath = path.join(outDir, title + '.pdf');
    await ensureCatalogClosed(page);
    await scrollFull(page);
    await printPdf(page, outPath);
    log(`REPRINTED ${outPath} (${(fs.statSync(outPath).size / 1048576).toFixed(1)}MB)`);
    await context.close();
    return;
  }

  let count = 0, printed = 0, skipped = 0;
  let lastUrl = '';
  while (count < maxCount) {
    count++;
    await waitContent(page);
    const curUrl = page.url();
    const title = sanitize(await page.title());
    log(`--- #${count} ${title} | ${curUrl}`);

    const outPath = path.join(outDir, title + '.pdf');
    if (fs.existsSync(outPath)) {
      log('SKIP exists: ' + outPath);
      skipped++;
    } else {
      try {
        await ensureCatalogClosed(page);
        await scrollFull(page);
        await printPdf(page, outPath);
        const sz = fs.statSync(outPath).size;
        if (sz < 500 * 1024) {
          fs.unlinkSync(outPath);
          log(`FAIL small pdf (${sz}B) deleted: ${title}`);
        } else {
          log(`SAVED ${outPath} (${(sz / 1048576).toFixed(1)}MB)`);
          printed++;
        }
      } catch (e) {
        log('PRINT ERROR: ' + e.message);
        await page.screenshot({ path: path.join(__dirname, `err_${count}.png`) });
      }
    }

    // 点击下一篇（只认真正的导航按钮，排除评论区正文里的“下一讲…”误匹配）
    const candidates = await findNext(page);
    const next = candidates.find(c => c.strong && !c.disabled);
    if (!next) {
      log('NO ENABLED NEXT NAV — finished (reached real end).');
      break;
    }
    log(`click next: "${next.text}" [${next.tag}.${next.cls}] @(${next.x},${next.y})`);
    lastUrl = curUrl;
    try {
      await page.mouse.click(next.x, next.y);
    } catch (e) { log('CLICK ERROR: ' + e.message); break; }
    await page.waitForTimeout(3500);
    if (page.url() === lastUrl && count > 1) {
      // URL 未变，再等久一点二次确认
      await page.waitForTimeout(3000);
      if (page.url() === lastUrl) {
        const t2 = await page.title();
        if (sanitize(t2) === title) { log('URL/title unchanged after next — real end. stop.'); break; }
      }
    }
  }
  log(`DONE. printed=${printed} skipped=${skipped} total=${count}`);
  fs.writeFileSync(STATUS_FILE, JSON.stringify({ done: true, printed, skipped, total: count }, null, 2), 'utf8');
  await context.close();
}

main().catch(e => { log('FATAL: ' + e.message); process.exit(1); });
