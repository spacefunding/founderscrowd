// Renders each reel frame-by-frame (30 fps, 1080x1920) and encodes an Instagram-ready MP4
// with a silent stereo track (add licensed music from Meta's Sound Collection in Ads Manager).
// Usage: NODE_PATH=$(npm root -g) node render-reels.js [invite steps math]
const { chromium } = require("playwright");
const { spawn } = require("child_process");
const path = require("path");

const FPS = 30;
const OUT = path.join(__dirname, "out", "reels");
const NAMES = { invite: "reel-1-invite-only", steps: "reel-2-check-a-deal", math: "reel-3-pays-for-itself" };
const ids = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(NAMES);

(async () => {
  const browser = await chromium.launch();
  for (const id of ids) {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    await page.goto("file://" + path.join(__dirname, "src", "reel.html") + "?id=" + id);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(500);
    const dur = await page.evaluate(() => REEL.dur);
    const out = path.join(OUT, NAMES[id] + ".mp4");
    const ff = spawn("ffmpeg", ["-v", "error", "-y",
      "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "png", "-i", "-",
      "-f", "lavfi", "-t", String(dur), "-i", "anullsrc=r=48000:cl=stereo",
      "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
      "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "128k", "-shortest",
      "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });
    const frames = Math.round(dur * FPS);
    for (let i = 0; i < frames; i++) {
      await page.evaluate((t) => render(t), i / FPS);
      const buf = await page.screenshot({ type: "png" });
      if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
    }
    ff.stdin.end();
    await new Promise((r) => ff.on("close", r));
    console.log(path.basename(out), `${dur}s`, frames, "frames");
    await page.close();
  }
  await browser.close();
})();
