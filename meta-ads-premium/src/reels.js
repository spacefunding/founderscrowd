// Scene scripts for the three Premium reels (1080x1920, 9:16).
// Safe area: text stays between y=220 and y=1500 and left of x=950 near the bottom (Instagram Reels UI).
const A = "../assets/";
const shot = (f, cap = "Preview · sample data") =>
  `<img class="shot" src="${A}${f}" alt=""><div class="cap">${cap}</div>`;
const kick = (t) => `<div class="kicker">${t}</div>`;
const tick = `<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="#FEA757" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>`;
const money = (v) => "$" + Math.round(v).toLocaleString("en-US");
const plain = (v) => Math.round(v).toLocaleString("en-US");

// Shared closing offer scene
const offer = (start, end) => ({
  start, end, bg: "cream",
  els: [
    { y: 330, at: 0, html: `<img src="${A}logo.png" alt="Founderscrowds" style="height:62px">` },
    { y: 460, at: 0.15, cls: "h2", html: `Founderscrowds <span class="em">Premium</span>` },
    { y: 660, at: 0.35, html: `<div class="offerbox"><div class="p">$100<small>/mo</small></div><div class="t">Founding rate, locked for life.<br>Rises to $220/mo later.<br>Cancel anytime · 14-day money-back guarantee</div></div>` },
    { y: 1220, at: 0.7, html: `<span class="pill">founderscrowds.com →</span>` },
    { y: 1370, at: 0.9, w: 860, cls: "body", style: "font-size:28px", html: `Founderscrowds is a media company, not a broker-dealer or investment adviser. Not investment advice. Investing in private companies involves risk, including loss of capital.` },
  ],
});

const REELS = {
  // Reel 1: invite-only hook → app tour → offer
  invite: {
    dur: 18,
    scenes: [
      { start: 0, end: 3.0, bg: "cream", els: [
        { y: 380, at: -1, html: kick("Private markets") },
        { y: 460, at: -1, cls: "h1", html: `The best private deals used to be <span class="em">invite&#8209;only.</span>` },
        { y: 1120, at: 0.9, cls: "body", style: "font-size:48px", html: "For decades, the biggest private companies were open only to insiders." },
      ]},
      { start: 3.0, end: 5.6, bg: "dark", els: [
        { y: 300, at: 0, cls: "h1", html: `Now the research fits in <span class="em">one app.</span>` },
        { y: 880, at: 0.4, x: 36, w: 1008, kb: true, html: shot("shot-index-top.png") },
      ]},
      { start: 5.6, end: 8.4, bg: "dark", els: [
        { y: 280, at: 0, html: kick("Private Markets Index") },
        { y: 350, at: 0.1, cls: "h2", html: "The top 1,000 private companies. Updated daily." },
        { y: 860, at: 0.35, x: 36, w: 1008, kb: true, html: shot("shot-index-top.png") },
      ]},
      { start: 8.4, end: 11.2, bg: "dark", els: [
        { y: 280, at: 0, html: kick("Live transactions") },
        { y: 350, at: 0.1, cls: "h2", html: "Every major round, tender and secondary, as it's reported." },
        { y: 860, at: 0.35, x: 90, w: 900, kb: true, html: shot("shot-live-sector.png") },
      ]},
      { start: 11.2, end: 14.2, bg: "dark", els: [
        { y: 280, at: 0, html: kick("AI analyst") },
        { y: 350, at: 0.1, cls: "h2", html: "Ask about any company before you invest." },
        { y: 860, at: 0.35, x: 36, w: 1008, html: shot("shot-ai-compact.png") },
        { y: 1250, at: 0.8, x: 200, w: 760, type: "What are the risks in this deal?", html: `<div class="bubble"><span class="typed"></span></div>` },
      ]},
      offer(14.2, 18),
    ],
  },

  // Reel 2: "check a deal in 10 minutes" — 4 steps → offer
  steps: {
    dur: 20,
    scenes: [
      { start: 0, end: 3.0, bg: "cream", els: [
        { y: 420, at: -1, html: kick("Save this for your next deal") },
        { y: 500, at: -1, cls: "h1", html: `How to check a private deal in <span class="em">10 minutes.</span>` },
      ]},
      { start: 3.0, end: 6.0, bg: "dark", els: [
        { y: 260, at: 0, html: `<div class="step">1</div>` },
        { y: 430, at: 0.1, cls: "h2", html: "Find the company in the Private Markets Index." },
        { y: 900, at: 0.35, x: 36, w: 1008, kb: true, html: shot("shot-index-top.png") },
      ]},
      { start: 6.0, end: 9.0, bg: "dark", els: [
        { y: 260, at: 0, html: `<div class="step">2</div>` },
        { y: 430, at: 0.1, cls: "h2", html: "See where capital is moving in live transactions." },
        { y: 880, at: 0.35, x: 90, w: 900, kb: true, html: shot("shot-live-sector.png") },
      ]},
      { start: 9.0, end: 12.2, bg: "dark", els: [
        { y: 260, at: 0, html: `<div class="step">3</div>` },
        { y: 430, at: 0.1, cls: "h2", html: "Ask the AI analyst the hard questions." },
        { y: 860, at: 0.35, x: 36, w: 1008, html: shot("shot-ai-compact.png") },
        { y: 1250, at: 0.8, x: 200, w: 760, type: "Who are the main competitors?", html: `<div class="bubble"><span class="typed"></span></div>` },
      ]},
      { start: 12.2, end: 15.6, bg: "dark", els: [
        { y: 260, at: 0, html: `<div class="step">4</div>` },
        { y: 430, at: 0.1, cls: "h2", html: "Read the Friday Investment Memo." },
        { y: 760, at: 0.4, html: `<div class="check">${tick}Our view, with reasoning</div>` },
        { y: 880, at: 0.6, html: `<div class="check">${tick}Full deck &amp; financials</div>` },
        { y: 1000, at: 0.8, html: `<div class="check">${tick}Team &amp; market</div>` },
        { y: 1120, at: 1.0, html: `<div class="check">${tick}Risks &amp; terms</div>` },
      ]},
      offer(15.6, 20),
    ],
  },

  // Reel 3: the math — skip one bad deal and Premium pays for itself
  math: {
    dur: 19,
    scenes: [
      { start: 0, end: 3.0, bg: "dark", els: [
        { y: 420, at: -1, html: kick("Before your next check") },
        { y: 500, at: -1, cls: "h1", html: `Private market checks are big and <span class="em">hard to undo.</span>` },
      ]},
      { start: 3.0, end: 7.0, bg: "cream", els: [
        { y: 280, at: 0, html: kick("Example") },
        { y: 400, at: 0.1, html: `<div class="row"><span>Typical check</span><b>$10,000</b></div>` },
        { y: 580, at: 0.5, html: `<div class="row"><span>Deals you look at a year</span><b>6</b></div>` },
        { y: 760, at: 0.9, count: { to: 60000, fmt: money }, html: `<div class="row"><span>Capital at risk</span><b class="num"></b></div>` },
        { y: 980, at: 1.6, html: `<div class="row total"><span>A year of Premium</span><b>$1,000</b></div>` },
      ]},
      { start: 7.0, end: 10.2, bg: "cream", els: [
        { y: 440, at: 0, cls: "h1", html: `Skip one bad deal and Premium <span class="em">pays for itself.</span>` },
        { y: 1120, at: 0.6, cls: "body", style: "font-size:46px", html: "In this example, a year of Premium is 1.7% of the capital you'd put at risk." },
      ]},
      { start: 10.2, end: 14.4, bg: "dark", els: [
        { y: 280, at: 0, html: kick("A year of Premium") },
        { y: 400, at: 0.1, count: { to: 52, fmt: plain }, html: `<div class="stat"><b class="num"></b><span>Friday Investment Memos</span></div>` },
        { y: 620, at: 0.4, count: { to: 1000, fmt: plain }, html: `<div class="stat"><b class="num"></b><span>companies tracked in the Index</span></div>` },
        { y: 840, at: 0.7, count: { to: 250, fmt: (v) => plain(v) + "+" }, html: `<div class="stat"><b class="num"></b><span>live transactions logged</span></div>` },
        { y: 1060, at: 1.0, html: `<div class="stat" style="border-bottom:none"><b>24/7</b><span>AI analyst on every deal</span></div>` },
      ]},
      offer(14.4, 19),
    ],
  },
};
