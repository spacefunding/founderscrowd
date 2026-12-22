"""Generates the 4 Origin Homes feed directions as HTML posts (1080x1350).
Facts used come from the Origin ad sets and render library in Drive:
4.8★ Airbnb Guest Favorite, Jezel's review, 12 more villas, villas 150 m apart, telescope/pool/no neighbours,
sauna + cold plunge + skylight bed, 5 min to Jobos Beach, 15 min to BQN, nonstop from NYC, no passport,
own factory, first-50 20%-off-for-life offer. Every AI render carries an "Artist's rendering" label.
"""
import json, os, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, "src")
os.makedirs(SRC, exist_ok=True)

FONTS = """
@font-face{font-family:Cormorant;font-weight:500;src:url(../assets/fonts/cormorant-garamond-latin-500-normal.woff2)}
@font-face{font-family:Cormorant;font-weight:600;src:url(../assets/fonts/cormorant-garamond-latin-600-normal.woff2)}
@font-face{font-family:Cormorant;font-style:italic;font-weight:500;src:url(../assets/fonts/cormorant-garamond-latin-500-italic.woff2)}
@font-face{font-family:Cormorant;font-style:italic;font-weight:600;src:url(../assets/fonts/cormorant-garamond-latin-600-italic.woff2)}
@font-face{font-family:Caveat;font-weight:500;src:url(../assets/fonts/caveat-latin-500-normal.woff2)}
@font-face{font-family:Caveat;font-weight:700;src:url(../assets/fonts/caveat-latin-700-normal.woff2)}
@font-face{font-family:Archivo;font-weight:400;src:url(../assets/fonts/archivo-latin-400-normal.woff2)}
@font-face{font-family:Archivo;font-weight:600;src:url(../assets/fonts/archivo-latin-600-normal.woff2)}
@font-face{font-family:Archivo;font-weight:800;src:url(../assets/fonts/archivo-latin-800-normal.woff2)}
@font-face{font-family:Archivo;font-weight:900;src:url(../assets/fonts/archivo-latin-900-normal.woff2)}
@font-face{font-family:Inter;font-weight:400;src:url(../assets/fonts/inter-latin-400-normal.woff2)}
@font-face{font-family:Inter;font-weight:500;src:url(../assets/fonts/inter-latin-500-normal.woff2)}
@font-face{font-family:Inter;font-weight:600;src:url(../assets/fonts/inter-latin-600-normal.woff2)}
@font-face{font-family:Inter;font-weight:700;src:url(../assets/fonts/inter-latin-700-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
.p{position:relative;width:1080px;height:1350px;overflow:hidden;-webkit-font-smoothing:antialiased}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ar{position:absolute;right:34px;bottom:28px;font:500 20px Inter;color:rgba(255,255,255,.78);letter-spacing:.02em;text-shadow:0 1px 6px rgba(0,0,0,.5)}
.ar.dk{color:rgba(30,28,25,.6);text-shadow:none}
"""

def img(name, pos="50% 50%"):
    return f'<img class="bg" src="../assets/img/{name}.jpg" style="object-position:{pos}" alt="">'

AR = '<div class="ar">Artist\'s rendering</div>'

# ---------------------------------------------------------------- D1 Quiet luxury
D1 = """
.p{background:#EDE7DD;color:#1F1D1A}
.kick{font:600 22px Inter;letter-spacing:.32em;text-transform:uppercase}
.serif{font-family:Cormorant;font-weight:500;letter-spacing:-.01em}
.fade{position:absolute;inset:auto 0 0 0;height:520px;background:linear-gradient(to top,rgba(15,14,12,.55),rgba(15,14,12,0))}
.cap{position:absolute;left:72px;bottom:72px;color:#fff;font:italic 500 64px Cormorant;line-height:1.02;max-width:760px}
.tt{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:120px}
.tt .serif{font-size:96px;line-height:1.02}
.tt .kick{position:absolute;top:96px;color:#6B645A}
.tt .foot{position:absolute;bottom:96px;font:500 24px Inter;letter-spacing:.14em;color:#6B645A;text-transform:uppercase}
"""
def d1_photo(n, pos="50% 50%", cap=""):
    c = f'<div class="fade"></div><div class="cap">{cap}</div>' if cap else ""
    return img(n, pos) + c + AR
def d1_text(line, foot="Puerto Rico · Northwest coast"):
    return f'<div class="tt"><div class="kick">Origin</div><div class="serif">{line}</div><div class="foot">{foot}</div></div>'
def d1_quote():
    return ('<div class="tt" style="padding:110px 120px"><div class="kick">Our first guest</div>'
            '<div class="serif" style="font-size:180px;line-height:.6;color:#B49A74">&ldquo;</div>'
            '<div class="serif" style="font-style:italic;font-size:72px;line-height:1.08">I left the shade open at night and was able to look at the stars from bed.</div>'
            '<div style="margin-top:44px;font:500 26px Inter;color:#6B645A">Jezel, San Juan &nbsp;·&nbsp; ★ 4.8 Guest Favorite on Airbnb</div></div>')

D1_POSTS = [
    ("01", d1_photo("r39", "48% 50%", "Hidden in<br>plain sight.")),
    ("02", d1_text("Nobody can see in.<br><i>You see the whole Caribbean.</i>")),
    ("03", d1_photo("r28", "40% 50%")),
    ("04", d1_photo("r29", "50% 50%", "The ceiling<br>is the sky.")),
    ("05", d1_photo("r02", "50% 40%", "Can you<br>find the villa?")),
    ("06", d1_photo("r06", "35% 50%")),
    ("07", d1_quote()),
    ("08", d1_photo("r40b", "50% 50%", "Twelve villas.<br>150 m apart.")),
    ("09", d1_photo("r48", "50% 60%")),
    ("10", d1_photo("r44", "40% 50%")),
    ("11", d1_text("5 min to Jobos Beach.<br><i>15 min to BQN.</i><br>No passport.", "Nonstop from NYC")),
    ("12", d1_photo("r01v4", "38% 50%", "Origin.")),
]

# ---------------------------------------------------------------- D2 After dark
STARS = ",".join(f"radial-gradient(circle at {x}% {y}%, rgba(255,255,255,{a}) 0 {r}px, transparent {r+1}px)" for x, y, a, r in
                 [(8,12,.9,2),(22,30,.6,1),(37,8,.8,2),(55,22,.5,1),(71,14,.9,2),(88,9,.6,1),(93,33,.8,2),(12,48,.5,1),(30,62,.7,1),
                  (48,40,.4,1),(66,55,.8,2),(82,70,.5,1),(6,80,.7,2),(25,90,.5,1),(44,78,.9,2),(60,92,.6,1),(78,86,.4,1),(95,60,.7,1)])
D2 = f"""
.p{{background:#0B1220;color:#F4EFE6}}
.stars{{position:absolute;inset:0;background:{STARS}}}
.fade{{position:absolute;inset:auto 0 0 0;height:640px;background:linear-gradient(to top,rgba(5,9,18,.85),rgba(5,9,18,0))}}
.hl{{position:absolute;left:80px;right:80px;bottom:96px;font:500 92px Cormorant;line-height:.98;letter-spacing:-.01em}}
.hl i,.tt i{{color:#E8C77A}}
.lab{{font:600 22px Inter;letter-spacing:.3em;text-transform:uppercase;color:#E8C77A;margin-bottom:26px}}
.tt{{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:110px;text-align:left}}
.tt .big{{font:500 110px Cormorant;line-height:.98}}
.tt .sm{{font:400 30px Inter;color:#B8BCC8;margin-top:40px;line-height:1.45}}
.moon{{position:absolute;right:120px;top:130px;width:130px;height:130px;border-radius:50%;box-shadow:-28px 14px 0 0 #E8C77A}}
"""
def d2_photo(n, pos, lab, hl):
    return img(n, pos) + f'<div class="fade"></div><div class="hl"><div class="lab">{lab}</div>{hl}</div>' + AR
def d2_text(lab, big, sm, moon=False):
    return '<div class="stars"></div>' + ('<div class="moon"></div>' if moon else "") + \
        f'<div class="tt"><div class="lab">{lab}</div><div class="big">{big}</div><div class="sm">{sm}</div></div>'

D2_POSTS = [
    ("01", d2_photo("r14", "45% 50%", "In every villa", "A telescope.<br><i>A pool. Zero neighbours.</i>")),
    ("02", d2_photo("r47", "50% 50%", "After dark", "The water <i>glows</i> here.")),
    ("03", d2_text("Origin · Puerto Rico", "The lights go out.<br><i>The show begins.</i>", "Mirrored villas on the island's northwest coast.", moon=True)),
    ("04", d2_photo("r30", "50% 50%", "Stargazing", "Bring questions.<br><i>We bring the astronomer.</i>")),
    ("05", d2_photo("r25", "50% 45%", "Hot tub · 11 pm", "Just you two.")),
    ("06", d2_photo("r31", "45% 50%", "Blue hour", "Hidden by day.<br><i>Glowing by night.</i>")),
    ("07", d2_text("Our first guest", "&ldquo;I could look at the <i>stars from bed.</i>&rdquo;", "Jezel, San Juan · ★ 4.8 Guest Favorite on Airbnb")),
    ("08", d2_photo("r29", "50% 50%", "Skylight bed", "Fall asleep<br><i>under the Milky Way.</i>")),
    ("09", d2_photo("r39", "45% 50%", "Origin", "Book the night,<br><i>not the room.</i>")),
    ("10", d2_text("Night ritual", "Sauna.<br>Cold plunge.<br><i>Stars.</i>", "In every villa. Repeat until sunrise.")),
    ("11", d2_photo("r50", "50% 50%", "Arrive at dusk", "15 min from BQN.<br><i>No passport.</i>")),
    ("12", d2_photo("r33", "50% 55%", "Last light", "Dinner where<br><i>the sea ends.</i>")),
]

# ---------------------------------------------------------------- D3 Postcards
D3 = """
.p{background:#F4EEE4;color:#2A221C}
.frame{position:absolute;left:58px;right:58px;top:58px;bottom:250px;overflow:hidden;border-radius:6px}
.frame img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hand{position:absolute;left:70px;right:70px;bottom:70px;font:700 84px Caveat;line-height:1;color:#2A221C}
.hand small{display:block;font:600 22px Archivo;letter-spacing:.22em;text-transform:uppercase;color:#C65D3B;margin-bottom:14px}
.stamp{position:absolute;right:92px;top:92px;width:190px;height:190px;border-radius:50%;border:4px dashed rgba(255,255,255,.9);color:#fff;
  display:flex;align-items:center;justify-content:center;text-align:center;font:800 20px Archivo;letter-spacing:.14em;line-height:1.35;transform:rotate(-12deg);text-transform:uppercase}
.col{position:absolute;inset:0;padding:110px 96px;display:flex;flex-direction:column;justify-content:center}
.col .big{font:700 140px Caveat;line-height:.9}
.col ul{list-style:none;margin-top:56px;font:600 44px Archivo;line-height:1.7}
.col ul span{display:inline-block;width:200px;font:800 44px Archivo;opacity:.75}
.ar3{position:absolute;right:70px;bottom:40px;font:500 18px Inter;color:#8A7E72}
"""
def d3_card(n, pos, small, hand, stamp=None):
    s = f'<div class="stamp">{stamp}</div>' if stamp else ""
    return f'<div class="frame">{img(n, pos)}{s}</div><div class="hand"><small>{small}</small>{hand}</div><div class="ar3">Artist\'s rendering</div>'
def d3_col(bg, fg, big, items):
    lis = "".join(f"<li><span>{a}</span>{b}</li>" for a, b in items)
    return f'<div class="col" style="background:{bg};color:{fg}"><div class="big">{big}</div><ul>{lis}</ul></div>'

D3_POSTS = [
    ("01", d3_card("r32", "50% 60%", "Jobos Beach · 5 min", "dawn patrol before breakfast", "Northwest<br>coast<br>PR")),
    ("02", d3_col("#C65D3B", "#FFF6EC", "wish you<br>were here", [("5 min", "Jobos Beach"), ("15 min", "BQN airport"), ("0", "passports")])),
    ("03", d3_card("r33", "50% 55%", "Day 1 · sunset", "dinner with our feet in the sand")),
    ("04", d3_card("r46", "50% 50%", "The coral nursery", "we're growing a reef. come help.")),
    ("05", d3_card("r42", "50% 50%", "Family table", "everyone ends up at the same table")),
    ("06", d3_card("r38", "50% 70%", "Villa pool · golden hour", "no neighbours. just us.", "Origin<br>PR")),
    ("07", d3_col("#1F6F78", "#F2FBF9", "a day at<br>origin", [("6:00", "surf at Jobos"), ("9:00", "cliff yoga"), ("13:00", "snorkel the reef"), ("22:00", "telescope")])),
    ("08", d3_card("r43", "50% 50%", "6 am on the cliff", "sunrise salutations")),
    ("09", d3_card("r23", "50% 50%", "Bonfire night", "the best stories start here")),
    ("10", d3_card("r41", "50% 50%", "Spa over the Atlantic", "massage to the sound of the reef")),
    ("11", d3_card("r36", "50% 50%", "Work from the jungle", "your office has an ocean view")),
    ("12", d3_card("r01v4", "38% 50%", "Our villa", "a house made of mirrors", "Origin<br>PR")),
]

# ---------------------------------------------------------------- D4 Build in public
D4 = """
.p{background:#E6E3DE;color:#121212}
.chip{position:absolute;left:64px;top:64px;background:#FF5A1F;color:#121212;font:800 22px Archivo;letter-spacing:.14em;text-transform:uppercase;padding:14px 20px}
.fade{position:absolute;inset:auto 0 0 0;height:640px;background:linear-gradient(to top,rgba(0,0,0,.72),rgba(0,0,0,0))}
.cap{position:absolute;left:64px;right:64px;bottom:84px;color:#fff;font:900 96px Archivo;line-height:.92;text-transform:uppercase;letter-spacing:-.01em}
.num{position:absolute;inset:0;background:#121212;color:#fff;padding:100px 80px;display:flex;flex-direction:column;justify-content:flex-end}
.num b{font:900 520px Archivo;line-height:.78;color:#FF5A1F;letter-spacing:-.04em}
.num p{font:800 64px Archivo;line-height:1;text-transform:uppercase;margin-top:40px}
.num .chip{background:#fff}
.stmt{position:absolute;inset:0;padding:100px 80px;display:flex;flex-direction:column;justify-content:center}
.stmt h2{font:900 118px Archivo;line-height:.9;text-transform:uppercase;letter-spacing:-.02em}
.stmt h2 em{font-style:normal;color:#FF5A1F}
.stmt p{font:600 34px Archivo;margin-top:40px;opacity:.72;line-height:1.35}
"""
def d4_photo(n, pos, chip, cap):
    return img(n, pos) + f'<div class="fade"></div><div class="chip">{chip}</div><div class="cap">{cap}</div>' + AR
def d4_num(chip, n, txt):
    return f'<div class="num"><div class="chip">{chip}</div><b>{n}</b><p>{txt}</p></div>'
def d4_stmt(chip, h2, p, bg="#E6E3DE", fg="#121212"):
    return f'<div class="stmt" style="background:{bg};color:{fg}"><div class="chip">{chip}</div><h2>{h2}</h2><p>{p}</p></div>'

D4_POSTS = [
    ("01", d4_photo("r37b", "50% 50%", "Field note 12", "Set down.<br>Not built<br>on site.")),
    ("02", d4_num("Villas coming", "12", "Mirrored villas.<br>150 m apart.")),
    ("03", d4_photo("r37", "50% 50%", "Field note 11", "Our own<br>factory.")),
    ("04", d4_stmt("Why mirrors", "Nobody<br>sees in.<br><em>You see<br>everything.</em>", "The panels reflect the jungle by day. From inside, it's all ocean.")),
    ("05", d4_photo("r40b", "50% 50%", "Master plan", "Zero<br>neighbours.")),
    ("06", d4_stmt("Proof", "★ 4.8<br><em>Guest<br>Favorite.</em>", "On Airbnb, from our first villa. &ldquo;I could look at the stars from bed.&rdquo; Jezel", "#121212", "#fff")),
    ("07", d4_photo("r01v4", "38% 50%", "The villa", "Villa 01<br>of 12.")),
    ("08", d4_num("Founding guests", "50", "First 50 to stay:<br>20% off for life.")),
    ("09", d4_photo("r08", "50% 40%", "In every villa", "Sauna.<br>Cold<br>plunge.")),
    ("10", d4_stmt("The team", "A surfer +<br>an ocean<br><em>founder.</em>", "Four years of work to put a hotel nobody can see on Puerto Rico's coast.")),
    ("11", d4_photo("r20c", "50% 50%", "Impact", "We grow<br>coral.")),
    ("12", d4_num("Getting here", "15", "Minutes from BQN.<br>Nonstop from NYC.")),
]

DIRS = {
    "d1": ("Quiet luxury", D1, D1_POSTS),
    "d2": ("After dark", D2, D2_POSTS),
    "d3": ("Postcards", D3, D3_POSTS),
    "d4": ("Build in public", D4, D4_POSTS),
}

manifest = {}
for key, (title, css, posts) in DIRS.items():
    manifest[key] = []
    for pid, body in posts:
        name = f"{key}-{pid}"
        html = f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{title} {pid}</title><style>{FONTS}{css}</style></head><body><div class="p">{body}</div></body></html>'
        open(os.path.join(SRC, name + ".html"), "w").write(html)
        manifest[key].append(name)
json.dump(manifest, open(os.path.join(SRC, "manifest.json"), "w"), indent=1)
print(sum(len(v) for v in manifest.values()), "posts")
