// Renders every post HTML in src/ to out/posts/<name>.jpg (1080x1350).
const { chromium } = require("playwright");
const path = require("path"), fs = require("fs");
const SRC = path.join(__dirname, "src"), OUT = path.join(__dirname, "out", "posts");
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const man = JSON.parse(fs.readFileSync(path.join(SRC, "manifest.json")));
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const names of Object.values(man)) for (const n of names) {
    await page.goto("file://" + path.join(SRC, n + ".html"));
    await page.evaluate(() => document.fonts.ready);
    await page.waitForLoadState("networkidle");
    await page.screenshot({ path: path.join(OUT, n + ".jpg"), type: "jpeg", quality: 86 });
  }
  await browser.close();
  console.log("done");
})();
