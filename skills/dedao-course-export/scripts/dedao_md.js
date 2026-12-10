// 得到课程 -> Markdown 提取
// 用法: node dedao_md.js inspect <url>          探测正文容器结构
//       node dedao_md.js run <url> <outDir> [maxCount]  遍历下一篇提取全部讲次
const { chromium } = require('playwright-core');
const fs = require('fs');
const path = require('path');
const PROFILE_DIR = path.join(__dirname, 'dedao-profile');
const LOG_FILE = path.join(__dirname, 'dedao_md.log');

function log(msg) {
  const line = `[${new Date().toISOString()}] ${msg}`;
  fs.appendFileSync(LOG_FILE, line + '\n');
}

function sanitize(t) {
  return t.replace(/:/g, '：').replace(/\?/g, '？')
    .replace(/[\\/*"<>|]/g, '_').replace(/\s+/g, ' ').trim().slice(0, 120);
}

async function waitContent(page) {
  try { await page.waitForLoadState('networkidle', { timeout: 12000 }); }
  catch (e) { try { await page.waitForLoadState('load', { timeout: 8000 }); } catch (e2) {} }
  await page.waitForTimeout(1800);
}

// 滚动整页触发懒加载
async function scrollFull(page) {
  await page.evaluate(async () => {
    const delay = (ms) => new Promise(r => setTimeout(r, ms));
    const h = window.innerHeight;
    let y = 0;
    const max = document.body.scrollHeight;
    while (y < max) { window.scrollTo(0, y); y += Math.round(h * 0.8); await delay(220); }
    window.scrollTo(0, 0); await delay(300);
  });
}

// 探测正文容器
async function inspectContent(page) {
  const cands = await page.evaluate(() => {
    const out = [];
    for (const el of document.querySelectorAll('div,article,section')) {
      const t = (el.innerText || '').trim();
      if (t.length < 800) continue;
      const ps = el.querySelectorAll('p').length;
      const imgs = el.querySelectorAll('img').length;
      const cls = (el.className || '').toString().slice(0, 70);
      const id = el.id || '';
      out.push({ len: t.length, ps, imgs, cls, id, head: t.slice(0, 60).replace(/\n/g, '⏎') });
    }
    out.sort((a, b) => b.len - a.len);
    return out.slice(0, 12);
  });
  return cands;
}

// 从 DOM 提取正文并转 Markdown
async function extractMarkdown(page) {
  return await page.evaluate(() => {
    // 优先使用得到文章的精确正文容器
    let best = document.querySelector('.article-body') || document.querySelector('.editor-show');
    if (!best) {
      let bestScore = 0;
      for (const el of document.querySelectorAll('div,article,section')) {
        const t = (el.innerText || '').trim();
        if (t.length < 500) continue;
        const ps = el.querySelectorAll('p').length;
        if (ps < 5) continue;
        const score = Math.min(t.length, 20000) + ps * 50;
        if (score > bestScore) {
          const noise = /展开目录|回顶部|知识城邦|得到大脑|用户留言/.test(t);
          if (!noise) { bestScore = score; best = el; }
        }
      }
    }
    if (!best) return { ok: false, reason: 'NO_CONTENT_NODE' };

    const mdParts = [];
    const walk = (node) => {
      for (const child of node.children) {
        const tag = child.tagName.toLowerCase();
        if (/^h[1-6]$/.test(tag)) {
          const lv = Math.min(parseInt(tag[1]), 4);
          mdParts.push('\n' + '#'.repeat(lv) + ' ' + (child.innerText || '').trim() + '\n');
        } else if (tag === 'p') {
          const t = (child.innerText || '').trim();
          if (t) mdParts.push(t + '\n');
        } else if (tag === 'li') {
          const t = (child.innerText || '').trim();
          if (t) mdParts.push('- ' + t);
        } else if (tag === 'blockquote') {
          const t = (child.innerText || '').trim();
          if (t) mdParts.push('> ' + t.replace(/\n/g, '\n> ') + '\n');
        } else if (tag === 'img') {
          // 文字版不存图
        } else if (tag === 'br') {
          continue;
        } else if (child.children.length === 0) {
          const t = (child.innerText || '').trim();
          if (t && t.length > 1) mdParts.push(t + '\n');
        } else {
          // 只递归文本型子块，避免把交互控件文字带进来
          const style = getComputedStyle(child);
          if (style.display === 'none' || style.visibility === 'hidden') continue;
          walk(child);
        }
      }
    };
    walk(best);
    return { ok: true, text: mdParts.join('\n').replace(/\n{3,}/g, '\n\n').trim() };
  });
}

async function findNext(page) {
  return await page.evaluate(() => {
    const results = [];
    for (const el of document.querySelectorAll('a, button, div, span, li, i')) {
      const t = (el.innerText || '').trim();
      const cls = (el.className && el.className.baseVal !== undefined ? el.className.baseVal : el.className || '').toString();
      if (!t && !/next/i.test(cls)) continue;
      const exactText = t === '下一篇' || t === '下一讲' || t === '下期' || t === '下一节';
      const isNavCls = /next-btn|\bnext\b/i.test(cls) && !/prev/i.test(cls);
      const strong = (exactText || isNavCls) && t !== '回顶部';
      if (strong) {
        const r = el.getBoundingClientRect();
        const style = getComputedStyle(el);
        if (r.width > 0 && r.height > 0 && style.display !== 'none' && style.visibility !== 'hidden') {
          const disabled = el.getAttribute('disabled') !== null || /disabled/.test(cls);
          results.push({
            text: t.slice(0, 40), cls: cls.slice(0, 80), tag: el.tagName,
            x: Math.round(r.x + r.width / 2), y: Math.round(r.y + r.height / 2), disabled
          });
        }
      }
    }
    return results;
  });
}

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
    if (r === 'closed') { log('catalog was open -> closed'); await page.waitForTimeout(1000); }
  } catch (e) {}
}

async function main() {
  const [mode, url, outDir, maxCountArg, courseNameArg] = process.argv.slice(2);
  const maxCount = parseInt(maxCountArg || '140', 10);
  const courseName = courseNameArg || '';

  const context = await chromium.launchPersistentContext(PROFILE_DIR, {
    channel: 'chrome', headless: false,
    viewport: { width: 1280, height: 900 },
    args: ['--disable-blink-features=AutomationControlled']
  });
  const page = context.pages()[0] || await context.newPage();
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await waitContent(page);

  if (mode === 'inspect') {
    const cands = await inspectContent(page);
    const sample = await extractMarkdown(page);
    fs.writeFileSync(path.join(__dirname, 'dedao_md_inspect.json'),
      JSON.stringify({ candidates: cands, sampleOk: sample.ok, sampleReason: sample.reason || null, sampleText: sample.ok ? sample.text.slice(0, 800) : null }, null, 2), 'utf8');
    log('inspect done');
    await context.close();
    return;
  }

  fs.mkdirSync(outDir, { recursive: true });
  let count = 0, saved = 0, skipped = 0, fail = 0;
  while (count < maxCount) {
    count++;
    await waitContent(page);
    const rawTitle = await page.title();
    const title = sanitize(rawTitle.replace(/ - 得到APP$/, ''));
    if (/^得到APP/.test(rawTitle) && !rawTitle.includes(' - ')) {
      log(`--- #${count} [非文章页] ${rawTitle} — 停止`);
      break;
    }
    const outPath = path.join(outDir, title + '.md');
    if (fs.existsSync(outPath)) {
      log(`#${count} SKIP ${title}`);
      skipped++;
    } else {
      try {
        await ensureCatalogClosed(page);
        await scrollFull(page);
        const res = await extractMarkdown(page);
        if (!res.ok) { log(`FAIL extract #${count} ${title}: ${res.reason}`); fail++; }
        else {
          const src = courseName ? `> 来源：得到APP《${courseName}》\n\n` : '';
          const md = `# ${title}\n\n${src}${res.text}\n`;
          fs.writeFileSync(outPath, md, 'utf8');
          log(`SAVED ${outPath} (${res.text.length} chars)`);
          if (res.text.length < 300) log('WARN: suspiciously short');
          saved++;
        }
      } catch (e) { log(`FAIL #${count} ${title}: ${e.message}`); fail++; }
    }
    const next = (await findNext(page)).find(c => !c.disabled);
    if (!next) { log('NO NEXT — real end.'); break; }
    try { await page.mouse.click(next.x, next.y); } catch (e) { log('CLICK ERR: ' + e.message); break; }
    await page.waitForTimeout(2500);
  }
  log(`DONE saved=${saved} skipped=${skipped} fail=${fail} total=${count}`);
  await context.close();
}
main().catch(e => { log('FATAL: ' + e.message); process.exit(1); });
