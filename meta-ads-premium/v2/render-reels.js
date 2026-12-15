// v2 reels: renders frames (30 fps, 1080x1920) and builds a sound-effects track timed to the animation.
// Usage: NODE_PATH=$(npm root -g) node render-reels.js [ipo search chat]
const { chromium } = require("playwright");
const { spawn, execFileSync } = require("child_process");
const path = require("path");
const fs = require("fs");

const FPS = 30;
const OUT = path.join(__dirname, "out", "reels");
const SFXDIR = path.join(__dirname, "out", ".sfx");
const NAMES = { ipo: "Founderscrowds_Reel4_Stop_Finding_Out_At_IPO", search: "Founderscrowds_Reel5_Search_Hook", chat: "Founderscrowds_Reel6_Chat" };
const ids = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(NAMES);

// Synthesized, royalty-free UI sounds
const SOUNDS = {
  pop: ["-f", "lavfi", "-i", "aevalsrc='0.55*sin(2*PI*(620-1400*t)*t)*exp(-30*t)':s=48000:d=0.14"],
  tick: ["-f", "lavfi", "-i", "aevalsrc='0.22*sin(2*PI*2400*t)*exp(-180*t)':s=48000:d=0.05"],
  whoosh: ["-f", "lavfi", "-i", "anoisesrc=d=0.32:c=pink:a=0.35:r=48000,highpass=f=500,lowpass=f=4000,afade=t=in:d=0.16,afade=t=out:st=0.16:d=0.16"],
  swipe: ["-f", "lavfi", "-i", "anoisesrc=d=0.22:c=white:a=0.18:r=48000,highpass=f=1500,afade=t=in:d=0.05,afade=t=out:st=0.06:d=0.16"],
  slam: ["-f", "lavfi", "-i", "aevalsrc='0.95*sin(2*PI*(110-120*t)*t)*exp(-8*t)':s=48000:d=0.45"],
};

function buildSounds() {
  fs.mkdirSync(SFXDIR, { recursive: true });
  for (const [k, args] of Object.entries(SOUNDS)) {
    execFileSync("ffmpeg", ["-v", "error", "-y", ...args, "-ac", "2", path.join(SFXDIR, k + ".wav")]);
  }
}

function buildAudio(events, dur, out) {
  const inputs = [], chains = [];
  events.forEach((ev, i) => {
    inputs.push("-i", path.join(SFXDIR, ev.kind + ".wav"));
    const ms = Math.round(ev.t * 1000);
    chains.push(`[${i}:a]adelay=${ms}|${ms}[a${i}]`);
  });
  const mix = events.map((_, i) => `[a${i}]`).join("") + `amix=inputs=${events.length}:normalize=0,apad,atrim=0:${dur},alimiter=limit=0.9[out]`;
  execFileSync("ffmpeg", ["-v", "error", "-y", ...inputs, "-filter_complex", chains.join(";") + ";" + mix, "-map", "[out]", "-ar", "48000", "-ac", "2", out]);
}

(async () => {
  buildSounds();
  const browser = await chromium.launch();
  for (const id of ids) {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    await page.goto("file://" + path.join(__dirname, "src", "reel.html") + "?id=" + id);
    await page.evaluate(() => document.fonts.ready);
    await page.waitForTimeout(500);
    const { dur, events } = await page.evaluate(() => ({ dur: REEL.dur, events: SFX }));
    const wav = path.join(SFXDIR, id + ".wav");
    buildAudio(events.filter((e) => e.t < dur), dur, wav);
    const out = path.join(OUT, NAMES[id] + ".mp4");
    const ff = spawn("ffmpeg", ["-v", "error", "-y",
      "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "png", "-i", "-", "-i", wav,
      "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
      "-pix_fmt", "yuv420p", "-profile:v", "high", "-c:a", "aac", "-b:a", "160k", "-shortest",
      "-movflags", "+faststart", out], { stdio: ["pipe", "inherit", "inherit"] });
    const frames = Math.round(dur * FPS);
    for (let i = 0; i < frames; i++) {
      await page.evaluate((t) => render(t), i / FPS);
      const buf = await page.screenshot({ type: "png" });
      if (!ff.stdin.write(buf)) await new Promise((r) => ff.stdin.once("drain", r));
    }
    ff.stdin.end();
    await new Promise((r) => ff.on("close", r));
    console.log(path.basename(out), `${dur}s`, frames, "frames,", events.length, "sound cues");
    await page.close();
  }
  await browser.close();
})();
