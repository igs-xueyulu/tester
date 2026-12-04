// H5 網頁遊戲實玩用的控制伺服器（Playwright）。一個行程只服務一個登入狀態；代理用的行程只開放安全指令。
// 搭配同資料夾的 web.py（代理呼叫）與 web_enc.py（把錄影影格編成 mp4）。需要：node、playwright-core、Chrome 或 Chromium、
// 一個裝有 Pillow 與 PyAV 的 Python。
// 環境變數：
//   CTL_PORT        監聽埠（每個行程一個，例如主持人 9444、代理甲 9445、代理乙 9446）
//   CTL_PROFILE     登入狀態的名稱（存成 <CTL_STATE_DIR>/storage_<名稱>.json），一個行程固定一個，不能切換
//   CTL_OUT         截圖與影片輸出的資料夾（代理的工作資料夾）
//   CTL_AGENT=1     代理模式：不開放 eval、type、fill、clicksel、save、quit；goto 只能到 CTL_ALLOW_HOST
//   CTL_ALLOW_HOST  代理模式允許前往的主機名稱，逗號分隔（代理模式必填；不分大小寫，只接受 https）。
//                   goto 會先檢查；頁面自己跳轉或點連結讓「主頁面」離開清單時，控制行程會記一筆 GUARD 紀錄並導回
//                   上一個允許的網址。這是事後導回，不是攔截請求：內嵌的 iframe 與資源請求不受限。
//                   遊戲本體若是在另一個主機的頂層頁面，要把那個主機也列進來。
//   CTL_STATE_DIR   登入狀態檔的資料夾（預設是本檔旁的 state/）。代理的工具沒有讀寫它的指令；要真正隔離，
//                   請放在代理的工作資料夾之外，並用代理的沙箱或檔案權限擋住。
// 本服務只綁 127.0.0.1，沒有呼叫端身分驗證：同一台機器上知道埠號的程式都能呼叫。主持人行程的埠不要告訴代理。
// 代理行程沒有 /quit：由主持人先呼叫 /close，再結束該 node 行程（見 run_web_ctl.ps1 寫下的 .pid 檔）。
//   CTL_PYTHON      有 Pillow、PyAV 的 python（預設 python）
//   CTL_CHROME      Chrome／Chromium 執行檔路徑（不設就用系統安裝的 Chrome）
//   CTL_W／CTL_H／CTL_DSF  視窗尺寸與像素比（預設 402×874、2）
//   CTL_UA          使用者代理字串（預設 Android Chrome）
const http = require('http');
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright-core');
const { execFileSync } = require('child_process');

const PORT = +(process.env.CTL_PORT || 9444);
const PROFILE = process.env.CTL_PROFILE || 'default';
const OUT = path.resolve(process.env.CTL_OUT || path.join(__dirname, '..', 'host'));
const AGENT = process.env.CTL_AGENT === '1';
const ALLOW = (process.env.CTL_ALLOW_HOST || '').split(',').map(s => s.trim().toLowerCase()).filter(Boolean);
const W = +(process.env.CTL_W || 402), H = +(process.env.CTL_H || 874), DSF = +(process.env.CTL_DSF || 2);
const VIDEO_DIR = path.join(OUT, 'videos');
const SHOT_DIR = path.join(OUT, 'shots');
const PY = process.env.CTL_PYTHON || 'python';
const CHROME = process.env.CTL_CHROME || '';
const UA = process.env.CTL_UA || 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Mobile Safari/537.36';
const STATE_DIR = path.resolve(process.env.CTL_STATE_DIR || path.join(__dirname, 'state'));
if (!/^[\w\-.]{1,60}$/.test(PROFILE)) { console.error('CTL_PROFILE 只能用英數字、底線、減號、點'); process.exit(2); }
if (AGENT && !ALLOW.length) { console.error('代理模式必須設定 CTL_ALLOW_HOST'); process.exit(2); }
const STATE = path.join(STATE_DIR, 'storage_' + PROFILE + '.json');
fs.mkdirSync(VIDEO_DIR, { recursive: true });
fs.mkdirSync(SHOT_DIR, { recursive: true });
fs.mkdirSync(STATE_DIR, { recursive: true });

let browser, X = null; // X = { context, page, logs, recording }

const safeName = n => {
  if (!n) return null;
  if (!/^[\w\-.]{1,80}$/.test(n) || n.includes('..') || /^\.+$/.test(n)) throw new Error('名稱只能用英數字、底線、減號、點（不含 ..，也不能只有點）：' + n);
  return n;
};

async function open() {
  if (!browser) {
    const launch = {
      headless: true,
      args: ['--autoplay-policy=no-user-gesture-required', '--use-angle=d3d11', '--enable-gpu', '--ignore-gpu-blocklist'],
    };
    if (CHROME) launch.executablePath = CHROME; else launch.channel = 'chrome';
    browser = await chromium.launch(launch);
  }
  let url = null;
  if (X) {
    // 錄影中重開會丟掉還沒編碼的影格，所以先把目前這段錄影收尾成 mp4
    if (X.recording) { try { await handlers.stop(); } catch {} }
    // 注意：重開前會先把「目前」的登入狀態存檔。若帳號已被登出，這一步會把登出狀態寫進去；
    // 被踢下線時要先停掉行程、用主持人行程確認並重新登入，再重開代理行程（見 playtest-workflow.md）。
    try { url = X.page.url(); } catch {}
    try { await X.context.storageState({ path: STATE }); } catch {}
    try { await X.context.close(); } catch {}
  }
  const opts = {
    viewport: { width: W, height: H }, deviceScaleFactor: DSF, locale: 'zh-TW', timezoneId: 'Asia/Taipei',
    isMobile: true, hasTouch: true, userAgent: UA,
  };
  if (fs.existsSync(STATE)) opts.storageState = STATE;
  const context = await browser.newContext(opts);
  const page = await context.newPage();
  const logs = [];
  page.on('console', m => { logs.push(`[${Date.now()}] ${m.type()} ${m.text()}`); if (logs.length > 6000) logs.shift(); });
  page.on('pageerror', e => logs.push(`[${Date.now()}] PAGEERR ${e.message}`));
  X = { context, page, logs, recording: null, lastOk: null };
  if (AGENT) {
    // 主頁面被導到允許清單以外的主機時，記錄並導回（事後導回，不是攔截請求）
    const sx = X;
    page.on('framenavigated', fr => {
      if (fr !== page.mainFrame()) return;
      let u; try { u = new URL(fr.url()); } catch { return; }
      if (u.protocol !== 'http:' && u.protocol !== 'https:') return;
      if (u.protocol === 'https:' && ALLOW.includes(u.hostname)) { sx.lastOk = fr.url(); return; }
      logs.push(`[${Date.now()}] GUARD 主頁面離開允許的主機（${u.protocol}//${u.hostname}），導回`);
      page.goto(sx.lastOk || 'about:blank', { waitUntil: 'domcontentloaded', timeout: 60000 }).catch(() => {});
    });
  }
  if (url && url !== 'about:blank') { try { await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }); } catch {} }
  return 'opened ' + PROFILE + ' ' + W + 'x' + H + '@' + DSF;
}
const sess = () => { if (!X) throw new Error('尚未開啟，先 /open'); return X; };
const rel = f => path.relative(OUT, f).replace(/\\/g, '/');

const handlers = {
  open,
  async goto(q) {
    const u = new URL(q.url);
    if (AGENT && (u.protocol !== 'https:' || !ALLOW.includes(u.hostname))) throw new Error('只能前往 ' + ALLOW.join('、'));
    const { page } = sess(); await page.goto(q.url, { waitUntil: 'domcontentloaded', timeout: 60000 }); return page.url();
  },
  async url() { return sess().page.url(); },
  async shot(q) {
    const { page } = sess();
    const f = path.join(SHOT_DIR, (safeName(q.name) || ('s' + Date.now())) + '.png');
    await page.screenshot({ path: f });
    return rel(f);
  },
  async tap(q) { const { page } = sess(); await page.touchscreen.tap(+q.x, +q.y); return 'ok'; },
  async click(q) { const { page } = sess(); await page.mouse.click(+q.x, +q.y, { delay: +(q.delay || 60) }); return 'ok'; },
  async hover(q) { const { page } = sess(); await page.mouse.move(+q.x, +q.y, { steps: 5 }); return 'ok'; },
  async down(q) { const { page } = sess(); await page.mouse.move(+q.x, +q.y); await page.mouse.down(); return 'ok'; },
  async up() { const { page } = sess(); await page.mouse.up(); return 'ok'; },
  async wheel(q) { const { page } = sess(); await page.mouse.move(+q.x, +q.y); await page.mouse.wheel(+(q.dx || 0), +(q.dy || 0)); return 'ok'; },
  async drag(q) {
    const { page } = sess();
    await page.mouse.move(+q.x1, +q.y1); await page.mouse.down();
    if (q.hold) await page.waitForTimeout(+q.hold);
    await page.mouse.move(+q.x2, +q.y2, { steps: +(q.steps || 12) }); await page.mouse.up(); return 'ok';
  },
  async key(q) {
    if (AGENT && !/^(Escape|Enter|Space|ArrowUp|ArrowDown|ArrowLeft|ArrowRight|Backspace)$/.test(q.key)) throw new Error('代理只能按 Escape、Enter、Space、方向鍵、Backspace');
    const { page } = sess(); await page.keyboard.press(q.key); return 'ok';
  },
  async clicktext(q) {
    const { page } = sess();
    await page.getByText(q.text, { exact: q.exact === '1' }).nth(+(q.n || 0)).click({ timeout: 8000 }); return 'ok';
  },
  async text(q) { const { page } = sess(); return (await page.evaluate(() => document.body.innerText)).slice(0, +(q.n || 6000)); },
  async logs(q) { const x = sess(); const n = +(q.n || 50); const arr = q.grep ? x.logs.filter(l => l.includes(q.grep)) : x.logs; return arr.slice(-n).join('\n'); },
  async wait(q) { const { page } = sess(); await page.waitForTimeout(Math.min(+q.ms || 0, 15000)); return 'ok'; },
  async rec(q) { // CDP screencast 錄影
    const x = sess();
    if (x.recording) await handlers.stop();
    const name = safeName(q.name) || ('rec' + Date.now());
    const dir = path.join(VIDEO_DIR, '_frames', name);
    fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const cdp = await x.context.newCDPSession(x.page);
    const frames = [];
    cdp.on('Page.screencastFrame', async ev => {
      const fn = path.join(dir, String(frames.length).padStart(6, '0') + '.jpg');
      fs.writeFileSync(fn, Buffer.from(ev.data, 'base64'));
      frames.push({ fn, t: ev.metadata.timestamp });
      try { await cdp.send('Page.screencastFrameAck', { sessionId: ev.sessionId }); } catch {}
    });
    await cdp.send('Page.startScreencast', { format: 'jpeg', quality: 85, maxWidth: W * DSF, maxHeight: H * DSF, everyNthFrame: 1 });
    x.recording = { name, dir, cdp, frames, t0: Date.now() / 1000 };
    fs.writeFileSync(path.join(VIDEO_DIR, name + '_marks.txt'), '');
    return 'recording ' + name;
  },
  async mark(q) {
    const x = sess(); if (!x.recording) return 'not recording';
    const t = (Date.now() / 1000 - x.recording.t0).toFixed(3);
    fs.appendFileSync(path.join(VIDEO_DIR, x.recording.name + '_marks.txt'), t + '\t' + (q.text || '') + '\n');
    return t;
  },
  async stop() {
    const x = sess(); if (!x.recording) return 'not recording';
    const r = x.recording; x.recording = null;
    try { await r.cdp.send('Page.stopScreencast'); } catch {}
    await new Promise(res => setTimeout(res, 400));
    const fr = r.frames; if (!fr.length) return 'no frames';
    fs.writeFileSync(path.join(VIDEO_DIR, r.name + '_pts.json'), JSON.stringify(fr.map(f => +(f.t - fr[0].t).toFixed(4))));
    // 片尾補一格當結束時刻：每段影片最後一格會多停約 0.4 秒，量測時不要把它當成畫面停頓
    fr.push({ fn: fr[fr.length - 1].fn, t: Date.now() / 1000 });
    // 影片時間以 rec 開始為 0（與 _marks.txt 同一基準），保留真實影格時間（變動影格率），fxsheet 讀 PTS 才量得準
    const lf = path.join(r.dir, 'list.json');
    fs.writeFileSync(lf, JSON.stringify(fr.map(f => [f.fn, Math.max(0, f.t - r.t0)])));
    const out = path.join(VIDEO_DIR, r.name + '.mp4');
    execFileSync(PY, ['-I', path.join(__dirname, 'web_enc.py'), lf, out]);
    fs.rmSync(r.dir, { recursive: true, force: true });
    return rel(out) + ' frames=' + (fr.length - 1) + ' sec=' + (fr[fr.length - 1].t - fr[0].t).toFixed(1);
  },
  // 錄影 → 等 pre 毫秒 → 點一下（tap 或 drag）→ 等 post 毫秒 → 停；回傳動作時刻（相對影片起點）
  async recact(q) {
    const x = sess();
    await handlers.rec(q);
    await x.page.waitForTimeout(Math.min(+(q.pre || 500), 5000));
    const t = await handlers.mark({ text: q.text || 'act' });
    if (q.x2 != null) await handlers.drag({ x1: q.x, y1: q.y, x2: q.x2, y2: q.y2, steps: q.steps, hold: q.hold });
    else if (q.x != null) await x.page.touchscreen.tap(+q.x, +q.y);
    await x.page.waitForTimeout(Math.min(+(q.post || 1500), 20000));
    const r = await handlers.stop();
    return 'act@' + t + 's  ' + r;
  },
  async close() { const x = sess(); try { await x.context.storageState({ path: STATE }); } catch {} await x.context.close(); X = null; return 'closed'; },
};
// 只有主持人行程（沒有設 CTL_AGENT=1）才有的指令：登入、存登入狀態、結束
const HOST_ONLY = {
  async eval(q, body) { const { page } = sess(); const r = await page.evaluate(new Function('return (async()=>{' + body + '})()')); return typeof r === 'string' ? r : JSON.stringify(r, null, 1); },
  async fill(q, body) { const { page } = sess(); await page.fill(q.sel, q.value != null ? q.value : body); return 'ok'; },
  async type(q, body) { const { page } = sess(); await page.keyboard.type(q.text || body, { delay: 40 }); return 'ok'; },
  async clicksel(q) { const { page } = sess(); await page.click(q.sel, { timeout: 8000 }); return 'ok'; },
  async save() { const x = sess(); await x.context.storageState({ path: STATE }); return 'saved ' + PROFILE; },
  async quit() { setTimeout(() => process.exit(0), 300); if (X) { try { await X.context.storageState({ path: STATE }); } catch {} } if (browser) await browser.close(); return 'bye'; },
};
if (!AGENT) Object.assign(handlers, HOST_ONLY);

http.createServer(async (req, res) => {
  const u = new URL(req.url, 'http://x');
  const q = Object.fromEntries(u.searchParams);
  let body = '';
  req.on('data', c => body += c);
  req.on('end', async () => {
    const cmd = u.pathname.slice(1);
    res.setHeader('Content-Type', 'text/plain; charset=utf-8');
    try {
      const h = handlers[cmd];
      if (!h) { res.statusCode = 400; return res.end('不支援的指令：' + cmd); }
      res.end(String(await h(q, body)));
    } catch (e) { res.statusCode = 500; res.end('ERR ' + (e && e.message || e)); }
  });
}).listen(PORT, '127.0.0.1', () => console.log('ctl ' + PROFILE + ' on ' + PORT + (AGENT ? '（代理模式）' : '')));
