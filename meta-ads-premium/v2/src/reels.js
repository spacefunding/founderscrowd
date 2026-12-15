// v2 reel scripts (1080x1920). Text stays inside y 220–1500 and x 80–1000 (Instagram Reels UI).
const A = "../../assets/";
const shot = (f) => `<img class="shot" src="${A}${f}" alt=""><div class="cap">Founderscrowds app · preview, sample data</div>`;
const right = "display:flex;justify-content:flex-end;";
const L = (t) => `<span class="bub bl">${t}</span>`;
const R = (t) => `<span class="bub br">${t}</span>`;
const DOTS = `<span class="dots"><span></span><span></span><span></span></span>`;
const MAG = `<svg width="52" height="52" viewBox="0 0 24 24" fill="none" stroke="#6E6B64" stroke-width="2.4" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>`;
const tick = `<svg width="58" height="58" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#FEA757"/><path d="M17 8.5 10.5 15 7 11.5" fill="none" stroke="#141414" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const row = (t) => `<div style="display:flex;gap:26px;align-items:center;font-size:52px;font-weight:500">${tick}${t}</div>`;

const offer = (start, end, legal) => ({
  start, end, bg: "dark", cut: "whoosh", els: [
    { y: 300, at: 0, html: `<img src="${A}logo-white.png" alt="Founderscrowds" style="height:64px">` },
    { y: 430, at: 0.15, cls: "mid", style: "color:#A9A69F", strike: 0.45, html: `<span class="strike">$220/mo</span>`, sfx: "swipe" },
    { y: 560, at: 0.85, anim: "slam", sfx: "slam", html: `<div style="font-family:'Playfair Display';font-weight:700;font-size:230px;line-height:1">$100<span style="font-family:Inter;font-size:64px;font-weight:500;color:#A9A69F">/mo</span></div>` },
    { y: 840, at: 1.2, cls: "soft", html: `Founding rate, <span style="color:#fff;font-weight:600">locked for life.</span><br>Cancel anytime · 14-day money-back guarantee` },
    { y: 1080, at: 1.6, anim: "pop", sfx: "pop", html: `<span class="pill">Start Premium →</span>` },
    { y: 1260, at: 1.9, w: 860, style: "font-size:27px;line-height:1.4;color:#A9A69F", html: legal || "Founderscrowds is a media company, not a broker-dealer or investment adviser. Not investment advice. Private investments are risky, including loss of capital." },
  ],
});

const REELS = {
  // Reel 4 — kinetic hook: "Stop finding out at the IPO"
  ipo: {
    dur: 16.5,
    scenes: [
      { start: 0, end: 2.3, els: [
        { y: 420, at: -1, cls: "big", html: "Most people hear about a company" },
        { y: 930, at: 0.7, anim: "slam", sfx: "slam", cls: "big", style: "font-size:168px", html: "<i>on IPO day.</i>" },
      ]},
      { start: 2.3, end: 4.4, els: [
        { y: 470, at: 0.05, cls: "big", words: "Insiders watch it while it's still private." },
        { y: 1110, at: 1.2, cls: "soft", html: "The rounds. The secondaries. The valuations." },
      ]},
      { start: 4.4, end: 6.2, els: [
        { y: 560, at: 0.05, cls: "big", style: "font-size:150px", words: "Now you can" },
        { y: 740, at: 0.45, anim: "slam", sfx: "slam", cls: "big", style: "font-size:150px", html: `<span class="hl">too.</span>` },
        { y: 1080, at: 0.9, anim: "pop", html: `<img src="${A}logo-white.png" alt="Founderscrowds" style="height:72px">` },
      ]},
      { start: 6.2, end: 8.2, els: [
        { y: 320, at: 0, cls: "label", html: "Private Markets Index" },
        { y: 390, at: 0.05, cls: "mid", html: "Top 1,000 private companies. <i>Updated daily.</i>" },
        { y: 860, at: 0.25, x: 40, w: 1000, anim: "pop", sfx: "pop", kb: true, html: shot("shot-index-top.png") },
      ]},
      { start: 8.2, end: 10.1, els: [
        { y: 320, at: 0, cls: "label", html: "Live transactions" },
        { y: 390, at: 0.05, cls: "mid", html: "Every major round, <i>as it's reported.</i>" },
        { y: 820, at: 0.25, x: 140, w: 800, anim: "pop", sfx: "pop", kb: true, html: shot("shot-live-sector.png") },
      ]},
      { start: 10.1, end: 12.3, els: [
        { y: 320, at: 0, cls: "label", html: "AI analyst" },
        { y: 390, at: 0.05, cls: "mid", html: "Ask before <i>you invest.</i>" },
        { y: 720, at: 0.25, x: 40, w: 1000, anim: "pop", sfx: "pop", html: shot("shot-ai-compact.png") },
        { y: 1180, at: 0.8, style: right, anim: "pop", sfx: "pop", type: "What are the risks in this deal?", html: `<span class="bub br"><span class="typed"></span></span>` },
      ]},
      offer(12.3, 16.5),
    ],
  },

  // Reel 5 — search-bar hook
  search: {
    dur: 17,
    scenes: [
      { start: 0, end: 3.4, els: [
        { y: 380, at: -1, cls: "label", html: "Searched this so you don't have to" },
        { y: 470, at: -1, x: 60, w: 960, type: "how do insiders hear about private rounds first?", cps: 22, html: `<div class="search">${MAG}<span><span class="typed"></span><span class="caret"></span></span></div>` },
        { y: 820, at: 2.4, cls: "mid", html: "Short answer: <i>they track them before the headlines.</i>" },
      ]},
      { start: 3.4, end: 5.3, els: [
        { y: 520, at: 0.05, cls: "big", words: "Here's how to do it in one app." },
      ]},
      { start: 5.3, end: 7.3, els: [
        { y: 300, at: 0, cls: "big", style: "color:#FEA757;font-size:150px", html: "1" },
        { y: 470, at: 0.05, cls: "mid", html: "Find it in the Private Markets Index." },
        { y: 860, at: 0.25, x: 40, w: 1000, anim: "pop", sfx: "pop", kb: true, html: shot("shot-index-top.png") },
      ]},
      { start: 7.3, end: 9.3, els: [
        { y: 300, at: 0, cls: "big", style: "color:#FEA757;font-size:150px", html: "2" },
        { y: 470, at: 0.05, cls: "mid", html: "Check the latest rounds." },
        { y: 800, at: 0.25, x: 140, w: 800, anim: "pop", sfx: "pop", kb: true, html: shot("shot-live-sector.png") },
      ]},
      { start: 9.3, end: 11.5, els: [
        { y: 300, at: 0, cls: "big", style: "color:#FEA757;font-size:150px", html: "3" },
        { y: 470, at: 0.05, cls: "mid", html: "Ask the AI analyst." },
        { y: 720, at: 0.25, x: 40, w: 1000, anim: "pop", sfx: "pop", html: shot("shot-ai-compact.png") },
        { y: 1180, at: 0.8, style: right, anim: "pop", sfx: "pop", type: "Who are the main competitors?", html: `<span class="bub br"><span class="typed"></span></span>` },
      ]},
      { start: 11.5, end: 13.5, els: [
        { y: 300, at: 0, cls: "big", style: "color:#FEA757;font-size:150px", html: "4" },
        { y: 470, at: 0.05, cls: "mid", html: "Read the Friday Investment Memo." },
        { y: 760, at: 0.35, anim: "pop", sfx: "tick", html: row("Our view, with reasoning") },
        { y: 870, at: 0.55, anim: "pop", sfx: "tick", html: row("Full deck &amp; financials") },
        { y: 980, at: 0.75, anim: "pop", sfx: "tick", html: row("Team &amp; market") },
        { y: 1090, at: 0.95, anim: "pop", sfx: "tick", html: row("Risks &amp; terms") },
      ]},
      offer(13.5, 17),
    ],
  },

  // Reel 6 — text-message conversation (dramatization)
  chat: {
    dur: 16.5,
    scenes: [
      { start: 0, end: 6.4, bg: "chat", glow: false, els: [
        { y: 230, at: -1, x: 80, w: 920, style: "text-align:center;font-size:32px;color:#D6D2CA", html: `<div style="width:84px;height:84px;border-radius:50%;background:#3A3A3A;margin:0 auto 10px;display:flex;align-items:center;justify-content:center;font-size:40px;font-weight:600;color:#fff">A</div>Alex` },
        { y: 400, at: -1, html: L("how did you hear about that round before it was even news?") },
        { y: 600, at: 0.4, until: 1.2, dots: true, html: `<div style="${right}">${DOTS}</div>` },
        { y: 600, at: 1.2, anim: "pop", sfx: "pop", style: right, html: R("the live transactions feed in Founderscrowds") },
        { y: 800, at: 2.1, x: 380, w: 620, anim: "pop", sfx: "pop", html: `<img class="shot" src="${A}shot-live-sector.png" alt="" style="border-radius:34px">` },
        { y: 1250, at: 3.0, until: 3.8, dots: true, html: DOTS },
        { y: 1250, at: 3.8, anim: "pop", sfx: "pop", html: L("wait. it has an AI analyst too??") },
      ]},
      { start: 6.4, end: 12.2, bg: "chat", glow: false, cut: "none", els: [
        { y: 400, at: 0.1, anim: "pop", sfx: "pop", style: right, html: R("yep + a full deal memo every Friday") },
        { y: 620, at: 1.0, anim: "pop", sfx: "pop", html: L("how much?") },
        { y: 780, at: 1.6, until: 2.3, dots: true, html: `<div style="${right}">${DOTS}</div>` },
        { y: 780, at: 2.3, anim: "pop", sfx: "pop", style: right, html: R("$100/mo founding rate, locked for life") },
        { y: 1000, at: 3.3, anim: "pop", sfx: "pop", html: L("and if it's not for me?") },
        { y: 1160, at: 4.3, anim: "pop", sfx: "pop", style: right, html: R("14-day money-back guarantee") },
      ]},
      offer(12.2, 16.5, "Dramatization. App screens show sample data. Founderscrowds is a media company, not a broker-dealer or investment adviser. Not investment advice."),
    ],
  },
};
