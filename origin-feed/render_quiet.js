// Renders src/quiet/*.html (from manifest) to out/quiet/{feed,stories,highlights}/*.jpg
const { chromium } = require("playwright");
const path = require("path"), fs = require("fs");
const SRC = path.join(__dirname, "src", "quiet"), OUT = path.join(__dirname, "out", "quiet");
(async () => {
  const man = JSON.parse(fs.readFileSync(path.join(SRC, "manifest.json")));
  const jobs = [];
  for (const p of man.feed) for (const f of p.files) jobs.push(["feed", f]);
  for (const f of man.stories) jobs.push(["stories", f]);
  for (const f of man.highlights) jobs.push(["highlights", f]);
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  const over = [];
  for (const [dir, f] of jobs) {
    fs.mkdirSync(path.join(OUT, dir), { recursive: true });
    await page.setViewportSize({ width: 1080, height: f.h });
    await page.goto("file://" + path.join(SRC, f.name + ".html"));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForLoadState("networkidle");
    const o = await page.evaluate(() => [...document.querySelectorAll(".hd,.sub,.band p,.cap")].filter(e => { const r = e.getBoundingClientRect(); return r.right > 1080 || r.left < 0 || e.scrollWidth > e.clientWidth + 2; }).map(e => e.textContent.slice(0, 30)));
    if (o.length) over.push(f.name + ": " + o.join(" | "));
    await page.screenshot({ path: path.join(OUT, dir, f.name + ".jpg"), type: "jpeg", quality: 88 });
  }
  await browser.close();
  console.log(jobs.length, "rendered"); if (over.length) console.log("OVERFLOW\n" + over.join("\n"));
})();
