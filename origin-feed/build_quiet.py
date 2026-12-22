"""Origin Homes – "Quiet luxury" feed system, 10-week rollout.
Typeface: Hanken Grotesk (closest open match to the rounded sans on Origin's site / existing posts).
Outputs HTML into src/quiet/ and writes out/quiet/captions.md. Render with render_quiet.js.
Facts come from the Origin ad sets, render library, email sequence and Airbnb reviews in Drive.
Every AI render carries an "Artist's rendering" label.
"""
import json, os, datetime

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src", "quiet")
OUT = os.path.join(ROOT, "out", "quiet")
os.makedirs(SRC, exist_ok=True); os.makedirs(OUT, exist_ok=True)

FF = "".join(f"@font-face{{font-family:H;font-weight:{w};src:url(../../assets/fonts/hanken-grotesk-latin-{w}-normal.woff2)}}" for w in (300, 400, 500, 600, 700))
CSS = FF + """
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;overflow:hidden}
.p{position:relative;width:1080px;overflow:hidden;background:#EDE7DD;color:#1F1D1A;font-family:H;-webkit-font-smoothing:antialiased}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ar{position:absolute;right:34px;bottom:28px;font:500 20px H;color:rgba(255,255,255,.8);text-shadow:0 1px 6px rgba(0,0,0,.5)}
.ar.top{top:268px;bottom:auto}
.kick{font:600 22px H;letter-spacing:.3em;text-transform:uppercase}
.hd{font-weight:600;letter-spacing:-.025em}
.hd i{font-style:normal;font-weight:300}
.fade{position:absolute;inset:auto 0 0 0;height:560px;background:linear-gradient(to top,rgba(15,14,12,.58),rgba(15,14,12,0))}
.cap{position:absolute;left:72px;bottom:72px;color:#fff;max-width:800px}
.cap .hd{font-size:72px;line-height:1.02}
.cap .kick{color:rgba(255,255,255,.85);margin-bottom:22px}
.swipe{position:absolute;right:72px;top:80px;color:#fff;font:600 20px H;letter-spacing:.3em;text-transform:uppercase;display:flex;align-items:center;gap:16px;text-shadow:0 1px 6px rgba(0,0,0,.4)}
.swipe:after{content:"";width:80px;height:2px;background:#fff}
.tt{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:120px}
.tt>.kick{position:absolute;top:96px;color:#7A7266}
.tt .hd{font-size:92px;line-height:1.04}
.tt .sub{font:400 30px H;color:#6B645A;margin-top:36px;line-height:1.45}
.tt .foot{position:absolute;bottom:96px;font:500 22px H;letter-spacing:.2em;color:#7A7266;text-transform:uppercase}
.mark{font:300 160px H;line-height:.7;color:#B49A74}
.num{font:300 330px H;letter-spacing:-.05em;line-height:.85;color:#1F1D1A}
.split .ph{position:absolute;left:0;right:0;top:0;height:900px;overflow:hidden}
.band{position:absolute;left:0;right:0;top:900px;bottom:0;padding:62px 80px}
.band .no{font:600 20px H;letter-spacing:.3em;color:#8A8174;text-transform:uppercase}
.band .hd{font-size:72px;line-height:1.02;margin-top:22px}
.band p{font:400 29px H;color:#5E574E;line-height:1.45;margin-top:18px;max-width:880px}
.rfade{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(15,14,12,.3),rgba(15,14,12,0) 20%,rgba(15,14,12,.08) 40%,rgba(15,14,12,.66) 62%,rgba(15,14,12,.72) 78%,rgba(15,14,12,.4))}
.rc{position:absolute;left:0;right:0;text-align:center;color:#fff;padding:0 90px}
.rc .hd{font-size:104px;line-height:1.02}
.rc .kick{color:rgba(255,255,255,.85);margin-bottom:26px}
.rc .sub{font:400 32px H;margin-top:26px;color:rgba(255,255,255,.88);line-height:1.4}
"""

def img(n, pos="50% 50%"):
    return f'<img class="bg" src="../../assets/img/{n}.jpg" style="object-position:{pos}" alt="">'
AR = "<div class=\"ar\">Artist's rendering</div>"
ART = "<div class=\"ar top\">Artist's rendering</div>"

# ---------- building blocks ----------
def photo(n, pos="50% 50%", cap="", kick=""):
    c = f'<div class="fade"></div><div class="cap">{f"<div class=kick>{kick}</div>" if kick else ""}<div class="hd">{cap}</div></div>' if cap else ""
    return img(n, pos) + c + AR
def cover(n, pos, kick, cap):
    return img(n, pos) + f'<div class="fade"></div><div class="cap"><div class="kick">{kick}</div><div class="hd">{cap}</div></div><div class="swipe">Swipe</div>' + AR
def text(line, foot="Puerto Rico · Northwest coast", kick="Origin", sub=""):
    s = f'<div class="sub">{sub}</div>' if sub else ""
    return f'<div class="tt"><div class="kick">{kick}</div><div class="hd">{line}</div>{s}<div class="foot">{foot}</div></div>'
def quote(kick, q, who, foot="Puerto Rico · Northwest coast"):
    return (f'<div class="tt" style="padding:110px 120px"><div class="kick">{kick}</div><div class="mark">&ldquo;</div>'
            f'<div class="hd" style="font-size:66px;line-height:1.12;font-weight:500">{q}</div>'
            f'<div class="sub" style="font-size:27px">{who}</div><div class="foot">{foot}</div></div>')
def fact(kick, num, line, foot):
    return f'<div class="tt"><div class="kick">{kick}</div><div class="num">{num}</div><div class="hd" style="font-size:60px;margin-top:34px">{line}</div><div class="foot">{foot}</div></div>'
def split(n, pos, no, title, body):
    return f'<div class="split"><div class="ph">{img(n, pos)}{AR}</div><div class="band"><div class="no">{no}</div><div class="hd">{title}</div><p>{body}</p></div></div>'
def cta(pager, line="Reserve a<br><i>founding stay.</i>", sub="Link in bio"):
    return text(line, pager, sub=sub)
def reel(n, pos, title, sub="", top=1040):
    s = f'<div class="sub">{sub}</div>' if sub else ""
    return img(n, pos) + f'<div class="rfade"></div><div class="rc" style="top:{top}px"><div class="kick">Reel</div><div class="hd">{title}</div>{s}</div>' + ART

def pg(i, n): return f"{i:02d} / {n:02d}"

# ---------- 30 feed posts, in posting order ----------
# kind: single | carousel | reel. Each grid row (3 posts) = one week.
POSTS = []
def single(body, caption, alt): POSTS.append(dict(kind="single", slides=[body], caption=caption, alt=alt))
def carousel(slides, caption, alt): POSTS.append(dict(kind="carousel", slides=slides, caption=caption, alt=alt))
def reelc(body, caption, alt, storyboard): POSTS.append(dict(kind="reel", slides=[body], caption=caption, alt=alt, storyboard=storyboard))

TAGS_A = "#OriginHomes #PuertoRico #MirrorHouse #BoutiqueHotel #Isabela"
TAGS_B = "#OriginHomes #PuertoRicoTravel #DesignHotel #Stargazing #CaribbeanEscape"
TAGS_C = "#OriginHomes #PuertoRico #ModularArchitecture #BuildInPublic #DesignHotel"

# Week 1
single(photo("r39", "48% 50%", "Hidden in<br><i>plain sight.</i>"),
       "From the path, you see jungle. From the bed, you see the Atlantic.\n\nOrigin is a set of mirrored villas on Puerto Rico's northwest coast. The walls reflect everything around them, so the villa almost disappears.\n\nWe're building twelve. Follow along.\n\n" + TAGS_A,
       "Artist's rendering of a mirrored villa on a jungle cliff at night, reflecting palm trees and the Milky Way.")
single(text("Nobody can see in.<br><i>You see the whole Caribbean.</i>"),
       "Mirrored glass outside. Clear glass from the inside. Privacy without curtains, and the sea in every direction you look.\n\n" + TAGS_A,
       "Text card: Nobody can see in. You see the whole Caribbean.")
carousel([cover("r02", "50% 40%", "Why mirrors", "Can you find<br><i>the villa?</i>"),
          split("r28", "50% 50%", pg(2, 6) + " · By day", "It reflects<br>the jungle.", "From the outside, the villa takes on the colours of whatever surrounds it."),
          split("r31", "45% 50%", pg(3, 6) + " · By night", "It glows,<br>softly.", "Warm light behind the glass. Stars above. Nothing else for 150 metres."),
          split("r11", "50% 50%", pg(4, 6) + " · From inside", "All you see<br>is the sea.", "The glass is one-way. Your view is the whole coastline."),
          text("Built so the island<br><i>stays the star.</i>", pg(5, 6)),
          cta(pg(6, 6))],
         "Swipe to find it.\n\nWe use mirror glass for one reason: the island is the view, not the building. By day, the villa reflects the jungle. By night, it glows. From inside, all you see is the sea.\n\nReserve a founding stay. Link in bio.\n\n" + TAGS_A,
         "Carousel. Artist's renderings of a mirrored villa hidden in jungle, glowing at night, and the sea view from the bed.")
# Week 2
reelc(reel("r50", "50% 50%", "A house<br><i>made of mirrors.</i>"),
      "Would you sleep in a house made of mirrors?\n\nNobody can see in. You see everything.\n\n" + TAGS_A,
      "Reel cover. Artist's rendering of a mirrored villa at blue hour with a pool.",
      "0–2s slow push on R50 · 2–5s R39 night · 5–8s R11 view from bed · 8–10s R01 v4 + 'Origin · Puerto Rico'")
single(photo("r29", "50% 50%", "The ceiling<br><i>is the sky.</i>"),
       "A skylight over the bed. Our first guest left the shade open and fell asleep under the stars. Every new villa gets one.\n\n" + TAGS_B,
       "Artist's rendering of a bed beneath an open skylight showing the Milky Way.")
single(quote("Our first guest", "I left the shade open at night and was able to look at the stars from bed.", "Jezel, San Juan &nbsp;·&nbsp; ★ 4.8 Guest Favorite on Airbnb"),
       "Our first guest, in her own words. ★ 4.8, Guest Favorite on Airbnb.\n\nThank you, Jezel. Twelve more villas are on the way.\n\n" + TAGS_A,
       "Quote card: “I left the shade open at night and was able to look at the stars from bed.” Jezel, San Juan. 4.8 Guest Favorite on Airbnb.")
# Week 3
carousel([cover("r06", "35% 50%", "Inside the villa", "Everything you<br><i>need. Nothing else.</i>"),
          split("r44", "40% 50%", pg(2, 6) + " · The suite", "The wall<br>opens.", "Slide the glass back and the deck, the pool and the ocean become part of the room."),
          split("r29", "50% 50%", pg(3, 6) + " · Skylight bed", "Fall asleep<br>under the stars.", "A skylight directly above the bed. Leave the shade open."),
          split("r14", "45% 50%", pg(4, 6) + " · Telescope", "Your own<br>observatory.", "A telescope on every deck, pointed at the open sky over the Atlantic."),
          split("r08", "50% 35%", pg(5, 6) + " · Sauna + plunge", "Heat,<br>then cold.", "A private sauna and cold plunge, steps from the bed."),
          cta(pg(6, 6))],
         "In every villa: a private pool, a telescope, a sauna, a cold plunge and a skylight over the bed. And zero neighbours.\n\nSwipe through.\n\n" + TAGS_A,
         "Carousel. Artist's renderings of the villa's pool deck, suite, skylight bed, telescope, sauna and cold plunge.")
single(text("A telescope. A pool.<br><i>Zero neighbors.</i>", "In every villa", sub="Plus sauna, cold plunge and a skylight bed."),
       "The whole list, in one line.\n\n" + TAGS_A,
       "Text card: A telescope. A pool. Zero neighbors. Plus sauna, cold plunge and a skylight bed.")
single(photo("r28", "40% 50%"),
       "No neighbours in sight. That's not a filter, it's the site plan.\n\n" + TAGS_A,
       "Artist's rendering of a mirrored villa with a pool on a jungle hillside at sunset.")
# Week 4
single(photo("r40b", "50% 50%", "Twelve villas.<br><i>150 m apart.</i>"),
       "Twelve villas, each at least 150 metres from the next. Close enough to walk to dinner. Far enough that you'll never hear anyone.\n\n" + TAGS_A,
       "Artist's rendering, aerial view of mirrored villas spread across jungle above a turquoise bay.")
reelc(reel("r43", "50% 50%", "Sunrise<br><i>to starlight.</i>", "One day at Origin"),
      "Sunrise yoga. Surf at Jobos. Stars from the deck.\n\nA day at Origin, in ten seconds.\n\n" + TAGS_B,
      "Reel cover. Artist's rendering of sunrise yoga on a cliff deck.",
      "Cuts on the beat, 1.2s each: R43 yoga · R32 surf · R46 snorkel · R41 spa · R42 dinner · R30 stargazing · R29 bed · end card")
single(text("5 min to Jobos Beach.<br><i>15 min to BQN.</i><br>No passport.", "Nonstop from NYC", kick="Getting here"),
       "Closer than it looks: nonstop from New York to Aguadilla (BQN), 15 minutes to the villas, 5 minutes to Jobos Beach. No passport needed for U.S. citizens.\n\n" + TAGS_A,
       "Text card: 5 min to Jobos Beach. 15 min to BQN. No passport. Nonstop from NYC.")
# Week 5
single(photo("r48", "50% 60%", "Arrive<br><i>on foot.</i>"),
       "The last stretch is a lantern-lit garden path, and then the villa appears out of the trees.\n\n" + TAGS_A,
       "Artist's rendering of a couple walking a lantern-lit jungle path toward a mirrored villa at dusk.")
carousel([cover("r32", "50% 60%", "A day at Origin", "Six moments,<br><i>one day.</i>"),
          split("r43", "50% 50%", pg(2, 7) + " · 6:30", "Sunrise yoga<br>on the cliff.", "The deck faces east. Bring nothing but water."),
          split("r46", "50% 50%", pg(3, 7) + " · 10:00", "Snorkel the<br>coral nursery.", "Snorkel out to the reef we're helping restore."),
          split("r41", "50% 50%", pg(4, 7) + " · 16:00", "A spa over<br>the Atlantic.", "Massage to the sound of the reef. Hot pool, then cold plunge."),
          split("r42", "50% 50%", pg(5, 7) + " · 19:30", "Dinner, open<br>to the breeze.", "One long table, the sea on one side and the jungle on the other."),
          split("r30", "50% 50%", pg(6, 7) + " · 22:00", "Stars, with<br>an astronomer.", "Bring your questions. We'll bring the telescope."),
          cta(pg(7, 7))],
         "What a day at Origin will look like once all twelve villas open. Surf at sunrise, the reef at ten, the spa at four, stars at ten.\n\nWhich one are you booking first?\n\n" + TAGS_B,
         "Carousel. Artist's renderings: surfing at sunrise, cliff yoga, snorkelling a coral nursery, cliff spa, open-air dinner, stargazing.")
single(photo("r44", "40% 50%"),
       "Morning light, glass wall open.\n\n" + TAGS_A,
       "Artist's rendering of a calm suite interior with the glass wall open to an ocean view.")
# Week 6
single(text("Hot.<br>Cold.<br><i>Quiet.</i>", "Sauna + cold plunge in every villa", kick="The ritual"),
       "Ten minutes of heat. Two of cold. Then lie on the deck and do nothing at all.\n\n" + TAGS_A,
       "Text card: Hot. Cold. Quiet. Sauna and cold plunge in every villa.")
single(photo("r08", "50% 35%", "Heat,<br><i>then the plunge.</i>"),
       "The cold plunge sits right outside the sauna door, facing the sunset.\n\n" + TAGS_A,
       "Artist's rendering of a man stepping into a cold plunge beside a sauna at sunset.")
reelc(reel("r02", "50% 45%", "Can you find<br><i>the villa?</i>", "Look closer"),
      "Can you find it? Hint: look for the reflection.\n\nAnswer at the end.\n\n" + TAGS_A,
      "Reel cover. Artist's rendering of a mirrored villa almost invisible among palms.",
      "0–3s slow zoom into R02 with text 'Can you find it?' · 3–5s circle highlight on the villa · 5–8s cut to R11 view from inside · end card")
# Week 7
single(photo("r41", "50% 50%", "A spa over<br><i>the Atlantic.</i>"),
       "A treatment pavilion on the cliff edge. Massage to the sound of the reef, hot pool, then cold plunge.\n\n" + TAGS_A,
       "Artist's rendering of an open-air spa pavilion with massage tables on a cliff above the ocean.")
single(quote("From our guests", "Super nice, clean, comfortable and private.", "Leany, Juana Díaz &nbsp;·&nbsp; ★ 4.8 Guest Favorite on Airbnb"),
       "Private was the word we were going for. Thank you, Leany.\n\n" + TAGS_A,
       "Quote card: “Super nice, clean, comfortable and private.” Leany, Juana Díaz. 4.8 Guest Favorite on Airbnb.")
single(photo("r47", "50% 50%", "The water<br><i>glows here.</i>"),
       "Puerto Rico is one of the few places on earth with bioluminescent bays. Add a night paddle to your trip.\n\n" + TAGS_B,
       "Artist's rendering of a kayaker on glowing blue bioluminescent water under the stars.")
# Week 8
carousel([cover("r33", "50% 55%", "Getting here", "Closer than<br><i>you think.</i>"),
          fact("Getting here", "1", "nonstop flight from New York.", pg(2, 6)),
          fact("Getting here", "15", "minutes from Aguadilla (BQN).", pg(3, 6)),
          fact("Getting here", "5", "minutes to Jobos Beach.", pg(4, 6)),
          fact("Getting here", "0", "passports for U.S. citizens.", pg(5, 6)),
          cta(pg(6, 6))],
         "The Caribbean, without the passport. Nonstop from NYC to BQN, 15 minutes to the villas, 5 minutes to Jobos Beach.\n\nSave this for your next long weekend.\n\n" + TAGS_A,
         "Carousel. Cover: Artist's rendering of a candlelit dinner table on the beach at sunset. Slides: 1 nonstop flight from New York, 15 minutes from BQN, 5 minutes to Jobos Beach, 0 passports for U.S. citizens.")
single(photo("r42", "50% 50%", "Dinner with<br><i>the doors open.</i>"),
       "One long table, the sea breeze, and nothing between you and the ocean.\n\n" + TAGS_A,
       "Artist's rendering of guests at an open-air restaurant table at dusk with a chef serving.")
single(text("Come for the stars.<br><i>Stay for the quiet.</i>"),
       "That's the whole pitch.\n\n" + TAGS_B,
       "Text card: Come for the stars. Stay for the quiet.")
# Week 9
reelc(reel("r37", "50% 50%", "Built in our<br><i>own factory.</i>", "Behind the glass"),
      "We build every villa ourselves, in our own factory. Then we truck it to the coast and set it down.\n\nNo contractors. No shortcuts.\n\n" + TAGS_C,
      "Reel cover. Artist's rendering of mirrored villa modules in a factory.",
      "0–3s R37 factory floor · 3–6s R37b crane lowering a villa · 6–9s R01 v4 finished villa · text: 'Built. Delivered. Set down.'")
single(photo("r37b", "50% 50%", "Set down,<br><i>not built on site.</i>"),
       "Built in our factory, trucked to the coast, lowered into place. That's how a villa arrives.\n\n" + TAGS_C,
       "Artist's rendering of a crane lowering a mirrored villa onto a jungle site by the sea.")
single(text("We build them.<br>We deliver them.<br><i>We set them down.</i>", "Our own factory · No contractors", kick="How it works"),
       "A surfer and an ocean entrepreneur spent four years on this. Every villa is ours, start to finish.\n\n" + TAGS_C,
       "Text card: We build them. We deliver them. We set them down. Our own factory, no contractors.")
# Week 10
single(photo("r20c", "50% 50%", "We're growing<br><i>a reef.</i>"),
       "Part of the plan: a coral nursery offshore, and snorkel trips for guests who want to help it grow.\n\n" + TAGS_A,
       "Artist's rendering of a snorkeler above coral growing on underwater nursery frames.")
carousel([cover("r38", "50% 70%", "Founding guests", "Be one of<br><i>the first fifty.</i>"),
          fact("Founding guests", "50", "founding guests. That's all.", pg(2, 5)),
          fact("Founding guests", "20%", "off, for life.", pg(3, 5)),
          fact("Founding guests", "$50", "refundable deposit holds your place.", pg(4, 5)),
          cta(pg(5, 5), "Reserve a<br><i>founding stay.</i>", "Link in bio · Refundable anytime")],
         "The first 50 guests get 20% off every stay, for life. A $50 refundable deposit holds your place.\n\nLink in bio.\n\n" + TAGS_A,
         "Carousel. Cover: Artist's rendering of a couple sitting at an infinity pool edge at sunset. Slides: 50 founding guests, 20% off for life, $50 refundable deposit.")
single(photo("r01v4", "38% 50%", "Origin."),
       "Twelve mirrored villas. One coast. Reserve a founding stay, link in bio.\n\n" + TAGS_A,
       "Artist's rendering of a long mirrored villa on a cliff at sunset reflecting palms and ocean.")

# ---------- stories (1080x1920) ----------
STORIES = [
    ("s1-poll", img("r50", "50% 50%") + '<div class="rfade" style="background:linear-gradient(to bottom,rgba(15,14,12,.55),rgba(15,14,12,0) 45%)"></div>'
     '<div class="rc" style="top:300px"><div class="kick">Quick question</div><div class="hd" style="font-size:92px">Would you sleep<br>in a house<br><i>made of mirrors?</i></div></div>' + AR,
     "Add a poll sticker at around y=1350: “Yes, tonight” / “I'd need a tour first”"),
    ("s2-review", split("r29", "50% 50%", "★ 4.8 · Guest Favorite on Airbnb", "&ldquo;I could look at the<br><i>stars from bed.</i>&rdquo;", "Jezel, our first guest. Twelve more villas are on the way."),
     "Add a link sticker under the text: Reserve a founding stay"),
    ("s3-this-or-that", '<div style="position:absolute;left:0;right:0;top:0;height:960px;overflow:hidden">' + img("r43", "50% 50%") + '</div>'
     '<div style="position:absolute;left:0;right:0;top:960px;height:960px;overflow:hidden">' + img("r14", "45% 50%") + '</div>'
     '<div style="position:absolute;left:0;right:0;top:0;height:640px;background:linear-gradient(to bottom,rgba(15,14,12,.55),rgba(15,14,12,0))"></div>'
     '<div class="rc" style="top:300px"><div class="hd" style="font-size:84px;text-shadow:0 2px 18px rgba(0,0,0,.45)">Sunrise yoga</div></div>'
     '<div class="rc" style="top:1560px"><div class="hd" style="font-size:84px;text-shadow:0 2px 18px rgba(0,0,0,.45)">Stargazing</div></div>'
     '<div style="position:absolute;left:440px;top:860px;width:200px;height:200px;border-radius:50%;background:#EDE7DD;display:flex;align-items:center;justify-content:center;font:300 64px H">or</div>' + ART,
     "Add an emoji slider or poll on the centre line"),
    ("s4-founding", img("r38", "50% 60%") + '<div class="rfade" style="background:linear-gradient(to bottom,rgba(15,14,12,.6),rgba(15,14,12,0) 50%)"></div>'
     '<div class="rc" style="top:300px"><div class="kick">Founding guests</div><div class="hd" style="font-size:96px">Be one of<br><i>the first fifty.</i></div>'
     '<div class="sub">20% off for life · $50 refundable deposit</div></div>' + AR,
     "Add a link sticker at around y=1500: Reserve"),
    ("s5-getting-here", text("Nonstop from NYC.<br>15 min from BQN.<br>5 min to Jobos.<br><i>No passport.*</i>", "*For U.S. citizens", kick="Getting here"),
     "Add a link sticker under the text, or a question box: Ask us anything about getting here"),
    ("s6-night", img("r31", "45% 50%") + '<div class="rfade"></div>'
     '<div class="rc" style="top:1060px"><div class="kick">After dark</div><div class="hd">Hidden by day.<br><i>Glowing by night.</i></div></div>' + ART,
     "Add a music sticker; keep the lower 340 px clear"),
]

# ---------- highlight covers (1080x1920, word sits in the centre circle) ----------
HL = ["Villas", "Inside", "Guests", "Getting here", "Reserve"]
def hl(word):
    return ('<div style="position:absolute;left:190px;top:610px;width:700px;height:700px;border-radius:50%;border:2px solid #B49A74;'
            f'display:flex;align-items:center;justify-content:center;text-align:center"><div class="hd" style="font-size:{120 if len(word) < 8 else 96}px;font-weight:400;line-height:1">{word}</div></div>')

# ---------- write HTML + manifest ----------
def page(name, body, h):
    html = (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{name}</title><style>{CSS}'
            f'html,body{{height:{h}px}}.p{{height:{h}px}}</style></head><body><div class="p">{body}</div></body></html>')
    open(os.path.join(SRC, name + ".html"), "w").write(html)
    return {"name": name, "h": h}

man = {"feed": [], "stories": [], "highlights": []}
for i, p in enumerate(POSTS, 1):
    files = []
    for j, s in enumerate(p["slides"], 1):
        n = f"q{i:02d}" + (f"-{j}" if len(p["slides"]) > 1 else "") + ("-reel-cover" if p["kind"] == "reel" else "")
        files.append(page(n, s, 1920 if p["kind"] == "reel" else 1350))
    man["feed"].append({"n": i, "kind": p["kind"], "files": files})
for n, body, _ in STORIES: man["stories"].append(page(n, body, 1920))
for w in HL: man["highlights"].append(page("hl-" + w.lower().replace(" ", "-"), hl(w), 1920))
json.dump(man, open(os.path.join(SRC, "manifest.json"), "w"), indent=1)

# ---------- captions.md ----------
start = datetime.date(2027, 1, 4)  # first Monday after the holidays
days = [0, 2, 4]  # Mon / Wed / Fri
L = ["# Origin Homes · Quiet luxury · 10-week feed plan\n",
     "Typeface: Hanken Grotesk (600 for headlines, 300 for the lighter second line, 400/500 for labels).",
     "Palette: sand #EDE7DD, ink #1F1D1A, stone #7A7266, brass #B49A74.",
     "Every AI render is labelled “Artist's rendering” on the image. Keep that label if you re-crop.",
     "Schedule: Mon / Wed / Fri, one grid row per week. Post order = number order (#1 first).\n",
     "Please confirm before posting: the founding-guest offer (first 50, 20% off for life, $50 refundable deposit) is still current; the link in bio points to the reservation page.\n"]
for i, p in enumerate(POSTS, 1):
    d = start + datetime.timedelta(weeks=(i - 1) // 3, days=days[(i - 1) % 3])
    files = ", ".join(f["name"] + ".jpg" for f in man["feed"][i - 1]["files"])
    L.append(f"## {i:02d} · {d:%a %b %d} · {p['kind'].title()}\n")
    L.append(f"Files: {files}\n")
    if p["kind"] == "reel":
        L.append(f"Reel storyboard: {p['storyboard']}\n")
    L.append("Caption:\n\n" + "\n".join("> " + x if x else ">" for x in p["caption"].split("\n")) + "\n")
    L.append(f"Alt text: {p['alt']}\n")
L.append("## Stories\n")
for n, _, note in STORIES: L.append(f"- **{n}.jpg**: {note}")
L.append("\n## Highlight covers\n")
L.append(", ".join(f"hl-{w.lower().replace(' ', '-')}.jpg" for w in HL) + ". Upload as story images, then set as highlight covers; the word sits inside the circle crop.\n")
open(os.path.join(OUT, "captions.md"), "w").write("\n".join(L))
print(len(POSTS), "posts,", sum(len(f["files"]) for f in man["feed"]), "feed files,", len(STORIES), "stories,", len(HL), "highlights")
