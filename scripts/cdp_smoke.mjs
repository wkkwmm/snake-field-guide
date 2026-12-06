import fs from "node:fs/promises";
import path from "node:path";

const DEBUG_URL = "http://127.0.0.1:9222/json/list";
const APP_URL = "http://127.0.0.1:4173/";
const OUT_DIR = process.cwd();
const SCREENSHOT_DIR = path.join(OUT_DIR, "docs", "screenshots");
await fs.mkdir(SCREENSHOT_DIR, { recursive: true });

const targets = await (await fetch(DEBUG_URL)).json();
const target = targets.find((item) => item.type === "page" && item.url.startsWith(APP_URL));
if (!target) throw new Error("App page not found in Edge debug targets");

const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve, reject) => {
  ws.addEventListener("open", resolve, { once: true });
  ws.addEventListener("error", reject, { once: true });
});

let nextId = 1;
const pending = new Map();
const runtimeErrors = [];

ws.addEventListener("message", (event) => {
  const message = JSON.parse(event.data);
  if (message.id && pending.has(message.id)) {
    const { resolve, reject } = pending.get(message.id);
    pending.delete(message.id);
    if (message.error) reject(new Error(message.error.message));
    else resolve(message.result);
    return;
  }
  if (message.method === "Runtime.exceptionThrown") {
    runtimeErrors.push(message.params.exceptionDetails.text);
  }
  if (message.method === "Log.entryAdded" && message.params.entry.level === "error") {
    runtimeErrors.push(message.params.entry.text);
  }
});

function send(method, params = {}) {
  const id = nextId++;
  ws.send(JSON.stringify({ id, method, params }));
  return new Promise((resolve, reject) => pending.set(id, { resolve, reject }));
}

async function evaluate(expression, awaitPromise = false) {
  const result = await send("Runtime.evaluate", {
    expression,
    awaitPromise,
    returnByValue: true,
    userGesture: true,
  });
  if (result.exceptionDetails) {
    throw new Error(result.exceptionDetails.text || "Evaluation failed");
  }
  return result.result.value;
}

async function wait(ms = 250) {
  await new Promise((resolve) => setTimeout(resolve, ms));
}

async function saveScreenshot(name, { full = false } = {}) {
  const screenshot = await send("Page.captureScreenshot", {
    format: "png",
    captureBeyondViewport: full,
    fromSurface: true,
  });
  await fs.writeFile(path.join(SCREENSHOT_DIR, name), Buffer.from(screenshot.data, "base64"));
}

await send("Runtime.enable");
await send("Page.enable");
await send("Log.enable");
await send("Emulation.setDeviceMetricsOverride", {
  width: 1440,
  height: 1200,
  deviceScaleFactor: 1,
  mobile: false,
});

await send("Page.reload", { ignoreCache: true });
await wait(700);
runtimeErrors.length = 0;

await evaluate(`new Promise((resolve, reject) => {
  let tries = 0;
  const timer = setInterval(() => {
    if (document.querySelectorAll('.species-card').length >= 34) {
      clearInterval(timer);
      resolve(true);
    } else if (tries++ > 80) {
      clearInterval(timer);
      reject(new Error('Timed out waiting for species cards'));
    }
  }, 100);
})`, true);

const initial = await evaluate(`({
  title: document.title,
  cards: document.querySelectorAll('#results-grid .species-card').length,
  count: document.querySelector('#result-count').textContent,
  firstNames: [...document.querySelectorAll('#results-grid h3')].slice(0, 4).map((el) => el.textContent.trim()),
  credits: document.querySelectorAll('#credits-grid .credit-item').length
})`);

await evaluate(`document.querySelector('#color-options [data-value="绿色"]').click()`);
await wait();
const green = await evaluate(`({
  count: document.querySelector('#result-count').textContent,
  names: [...document.querySelectorAll('#results-grid h3')].map((el) => el.textContent.trim()),
  clues: document.querySelector('#active-clues').textContent.replace(/\\s+/g, ' ').trim()
})`);

await evaluate(`(() => {
  const box = document.querySelector('#smart-description');
  box.value = '云南水边，通体绿色，尾巴尖有点红，没敢靠近看头型。';
  document.querySelector('#smart-parse').click();
})()`);
await wait();
const smart = await evaluate(`({
  status: document.querySelector('#smart-status').textContent.trim(),
  clues: document.querySelector('#active-clues').textContent.replace(/\\s+/g, ' ').trim(),
  count: document.querySelector('#result-count').textContent,
  names: [...document.querySelectorAll('#results-grid h3')].slice(0, 5).map((el) => el.textContent.trim())
})`);
await evaluate(`window.scrollTo({ top: 0, behavior: 'auto' })`);
await wait(250);
await saveScreenshot("results-filtered.png");

await evaluate(`document.querySelector('#reset-filters').click()`);
await wait();
await evaluate(`(() => {
  const input = document.querySelector('#name-search');
  input.value = '眼镜王蛇';
  document.querySelector('#hero-search').requestSubmit();
})()`);
await wait();
const search = await evaluate(`({
  count: document.querySelector('#result-count').textContent,
  names: [...document.querySelectorAll('#results-grid h3')].map((el) => el.textContent.trim())
})`);

await evaluate(`document.querySelector('[data-open-species="hannah"]').click()`);
await wait();
const detail = await evaluate(`({
  open: document.querySelector('#species-dialog').open,
  title: document.querySelector('#species-dialog-title').textContent.trim(),
  risk: document.querySelector('#species-dialog .risk-badge').textContent.trim(),
  sections: document.querySelectorAll('#species-dialog .detail-section').length
})`);
await saveScreenshot("species-detail.png");
await evaluate(`document.querySelector('[data-close-dialog="species-dialog"]').click()`);
await wait();

await evaluate(`document.querySelector('#reset-filters').click()`);
await wait();
await evaluate(`(() => {
  const buttons = [...document.querySelectorAll('#results-grid [data-compare]')].slice(0, 2);
  buttons.forEach((button) => button.click());
})()`);
await wait();
const compareTray = await evaluate(`({
  hidden: document.querySelector('#compare-tray').hidden,
  names: document.querySelector('#compare-tray-names').textContent.replace(/\\s+/g, ' ').trim(),
  disabled: document.querySelector('#compare-open').disabled
})`);
await evaluate(`document.querySelector('#compare-open').click()`);
await wait();
const compare = await evaluate(`({
  open: document.querySelector('#compare-dialog').open,
  columns: document.querySelectorAll('.compare-table thead th').length,
  rows: document.querySelectorAll('.compare-table tbody tr').length
})`);
await saveScreenshot("species-compare.png");
await evaluate(`document.querySelector('[data-close-dialog="compare-dialog"]').click()`);
await wait();
await evaluate(`document.querySelector('#compare-clear').click()`);
await wait();

await evaluate(`location.hash = '#safety'`);
await wait(450);
const safety = await evaluate(`({
  visible: !document.querySelector('#view-safety').hidden,
  title: document.querySelector('#view-safety h1').textContent.replace(/\\s+/g, ' ').trim()
})`);
await evaluate(`window.scrollTo({ top: 0, behavior: 'auto' })`);
await wait(200);
await saveScreenshot("safety-guide.png");

await evaluate(`location.hash = '#about'`);
await wait(450);
const about = await evaluate(`({
  visible: !document.querySelector('#view-about').hidden,
  credits: document.querySelectorAll('#credits-grid .credit-item').length
})`);

await evaluate(`location.hash = '#catalog'`);
await wait(450);
const catalog = await evaluate(`({
  visible: !document.querySelector('#view-catalog').hidden,
  cards: document.querySelectorAll('#catalog-grid .species-card').length
})`);
await evaluate(`window.scrollTo({ top: 0, behavior: 'auto' })`);
await wait(200);
await saveScreenshot("catalog.png");

await evaluate(`location.hash = '#search'`);
await wait(450);
await evaluate(`document.querySelectorAll('#results-grid img').forEach((img) => { img.loading = 'eager'; })`);
await wait(1800);
await evaluate(`(async () => {
  document.documentElement.style.scrollBehavior = 'auto';
  for (let y = 0; y < document.body.scrollHeight; y += 700) {
    window.scrollTo(0, y);
    await new Promise((resolve) => setTimeout(resolve, 120));
  }
  window.scrollTo(0, 0);
  await new Promise((resolve) => setTimeout(resolve, 900));
})()`, true);
const imageStatus = await evaluate(`({
  total: document.querySelectorAll('img').length,
  loaded: [...document.querySelectorAll('img')].filter((img) => img.complete && img.naturalWidth > 0).length,
  failed: [...document.querySelectorAll('img')].filter((img) => img.complete && img.naturalWidth === 0).map((img) => img.src)
})`);
await evaluate(`window.scrollTo(0, 0)`);
await saveScreenshot("home.png", { full: true });

await send("Emulation.setDeviceMetricsOverride", {
  width: 390,
  height: 844,
  deviceScaleFactor: 1,
  mobile: true,
});
await send("Page.reload", { ignoreCache: true });
await wait(1000);
await saveScreenshot("mobile-home.png");

const report = {
  initial,
  green,
  smart,
  search,
  detail,
  compareTray,
  compare,
  safety,
  about,
  catalog,
  imageStatus,
  runtimeErrors,
};

console.log(JSON.stringify(report, null, 2));
ws.close();
