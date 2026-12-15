// Renders each static ad (feed 1080x1350 and story 1080x1920) at 2x, then downsizes with ffmpeg.
// Usage: NODE_PATH=$(npm root -g) node render-ads.js
const { chromium } = require("playwright");
const { execFileSync } = require("child_process");
const path = require("path");
const fs = require("fs");

const SRC = path.join(__dirname, "src");
const OUT = path.join(__dirname, "out", "ads");
const TMP = path.join(OUT, ".tmp");
const ADS = ["ad4-stop-finding-out", "ad5-notes-checklist", "ad6-chat"];
const SIZES = { feed: [1080, 1350], story: [1080, 1920] };

(async () => {
  fs.mkdirSync(TMP, { recursive: true });
  const browser = await chromium.launch();
  for (const ad of ADS) {
    for (const [name, [w, h]] of Object.entries(SIZES)) {
      const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 });
      await page.goto("file://" + path.join(SRC, ad + ".html") + (name === "story" ? "#story" : ""));
      await page.evaluate(() => document.fonts.ready);
      await page.waitForTimeout(300);
      const overflow = await page.evaluate(() => {
        const a = document.querySelector(".ad");
        const limit = a.getBoundingClientRect().bottom - parseFloat(getComputedStyle(a).paddingBottom) + 1;
        const bad = [...a.children].filter((c) => c.getBoundingClientRect().bottom > limit);
        return bad.map((c) => (c.className || c.tagName) + " +" + Math.round(c.getBoundingClientRect().bottom - limit) + "px").join(", ");
      });
      const raw = path.join(TMP, `${ad}-${name}@2x.png`);
      await page.screenshot({ path: raw, clip: { x: 0, y: 0, width: w, height: h } });
      const out = path.join(OUT, `${ad}-${name}-${w}x${h}.png`);
      execFileSync("ffmpeg", ["-v", "error", "-y", "-i", raw, "-vf", `scale=${w}:${h}:flags=lanczos`, out]);
      console.log(`${path.basename(out)}${overflow ? "  ⚠ past safe area: " + overflow : ""}`);
      await page.close();
    }
  }
  await browser.close();
  fs.rmSync(TMP, { recursive: true, force: true });
})();
