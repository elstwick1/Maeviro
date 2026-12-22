import sys; sys.path.insert(0,'.')
import maeviro_lib as L
from render_util import to_png

W, H = 2400, 1500
P = L.PAL; INK = L.INK
b = []
b.append(L.text(60, 70, "MAEVIRO — CHARACTER MODEL SHEET", 40, P["charcoal"], "bold"))
b.append(L.text(60, 106, "MS-E · PROPS & INTERFACE SHEET · v001 · PROVISIONAL — NOT CANON LOCKED", 20, P["charcoal"], "normal", opacity=0.75))
b.append(f'<line x1="60" y1="128" x2="{W-60}" y2="128" stroke="{P["charcoal"]}" stroke-width="2" opacity="0.35"/>')

# ---- phone
def phone(x, y, w, h, screen_fn):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="{P["charcoal"]}" stroke="{INK}" stroke-width="3"/>'
    s += f'<rect x="{x+10}" y="{y+16}" width="{w-20}" height="{h-32}" rx="20" fill="#F7F4EC"/>'
    s += f'<rect x="{x+w/2-30}" y="{y+6}" width="60" height="8" rx="4" fill="{P["charcoal_sh"]}"/>'
    s += screen_fn(x+10, y+16, w-20, h-32)
    return s

def ui_today(x, y, w, h):
    s = f'<text x="{x+16}" y="{y+36}" font-family="DejaVu Sans" font-size="18" font-weight="bold" fill="{P["charcoal"]}">Today</text>'
    s += f'<text x="{x+w-16}" y="{y+36}" font-family="DejaVu Sans" font-size="11" fill="{P["charcoal"]}" text-anchor="end" opacity="0.6">Sel, 23 Des</text>'
    rows = [("07:10","Run — 5 km easy", P["orange"]), ("09:00","Work — 3 bookings", P["green"]),
            ("15:30","Build — fix login bug", P["tan"]), ("20:30","Wind down", P["charcoal"])]
    yy = y + 60
    for t,label,c in rows:
        s += f'<rect x="{x+14}" y="{yy}" width="6" height="42" rx="3" fill="{c}"/>'
        s += f'<text x="{x+28}" y="{yy+17}" font-family="DejaVu Sans" font-size="11" fill="{P["charcoal"]}" opacity="0.65">{t}</text>'
        s += f'<text x="{x+28}" y="{yy+34}" font-family="DejaVu Sans" font-size="12.5" fill="{P["charcoal"]}">{label}</text>'
        yy += 56
    # tab bar
    tabs = ["Today","Craft","Run","Build","Me"]
    s += f'<line x1="{x+8}" y1="{y+h-42}" x2="{x+w-8}" y2="{y+h-42}" stroke="{P["charcoal"]}" stroke-width="1" opacity="0.25"/>'
    for i,t in enumerate(tabs):
        tx = x + 26 + i*(w-52)/4
        s += f'<circle cx="{tx}" cy="{y+h-26}" r="7" fill="{P["green"] if i==0 else P["charcoal"]}" opacity="{1 if i==0 else 0.25}"/>'
        s += f'<text x="{tx}" y="{y+h-9}" font-family="DejaVu Sans" font-size="8.5" fill="{P["charcoal"]}" text-anchor="middle" opacity="{1 if i==0 else 0.55}">{t}</text>'
    return s

def ui_build(x, y, w, h):
    s = f'<text x="{x+16}" y="{y+36}" font-family="DejaVu Sans" font-size="18" font-weight="bold" fill="{P["charcoal"]}">Build</text>'
    s += f'<rect x="{x+14}" y="{y+54}" width="{w-28}" height="96" rx="10" fill="{P["cream_sh"]}"/>'
    s += f'<text x="{x+26}" y="{y+76}" font-family="DejaVu Sans" font-size="10.5" fill="{P["charcoal"]}" opacity="0.6">CURRENT TASK</text>'
    s += f'<text x="{x+26}" y="{y+98}" font-family="DejaVu Sans" font-size="13" font-weight="bold" fill="{P["charcoal"]}">Login flow fails on</text>'
    s += f'<text x="{x+26}" y="{y+116}" font-family="DejaVu Sans" font-size="13" font-weight="bold" fill="{P["charcoal"]}">screen wake</text>'
    s += f'<text x="{x+26}" y="{y+138}" font-family="DejaVu Sans" font-size="10.5" fill="{P["orange"]}">● needs reproduction</text>'
    s += f'<rect x="{x+14}" y="{y+164}" width="{w-28}" height="70" rx="10" fill="#fff" stroke="{P["charcoal"]}" stroke-width="1" stroke-opacity="0.25"/>'
    s += f'<text x="{x+26}" y="{y+186}" font-family="DejaVu Sans" font-size="10.5" fill="{P["charcoal"]}" opacity="0.6">NEXT STEP</text>'
    s += f'<text x="{x+26}" y="{y+208}" font-family="DejaVu Sans" font-size="12.5" fill="{P["charcoal"]}">Write down the repro</text>'
    s += f'<text x="{x+26}" y="{y+224}" font-family="DejaVu Sans" font-size="12.5" fill="{P["charcoal"]}">steps — then rest.</text>'
    # tab bar
    tabs = ["Today","Craft","Run","Build","Me"]
    s += f'<line x1="{x+8}" y1="{y+h-42}" x2="{x+w-8}" y2="{y+h-42}" stroke="{P["charcoal"]}" stroke-width="1" opacity="0.25"/>'
    for i,t in enumerate(tabs):
        tx = x + 26 + i*(w-52)/4
        s += f'<circle cx="{tx}" cy="{y+h-26}" r="7" fill="{P["green"] if i==3 else P["charcoal"]}" opacity="{1 if i==3 else 0.25}"/>'
        s += f'<text x="{tx}" y="{y+h-9}" font-family="DejaVu Sans" font-size="8.5" fill="{P["charcoal"]}" text-anchor="middle" opacity="{1 if i==3 else 0.55}">{t}</text>'
    return s

def ui_bug(x, y, w, h):
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="0" fill="#EDE8DC"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="54" rx="0" fill="{P["charcoal"]}"/>'
    s += f'<text x="{x+14}" y="{y+33}" font-family="DejaVu Sans" font-size="12.5" fill="#F1EEE6">Build · Login flow</text>'
    s += f'<text x="{x+14}" y="{y+78}" font-family="DejaVu Sans" font-size="10.5" fill="{P["charcoal"]}" opacity="0.65">step 3 of 4 — reproduce</text>'
    s += f'<rect x="{x+14}" y="{y+92}" width="{w-28}" height="118" rx="10" fill="#fff" stroke="{INK}" stroke-width="1.4"/>'
    s += f'<circle cx="{x+40}" cy="{y+122}" r="11" fill="{P["orange"]}"/>'
    s += f'<text x="{x+40}" y="{y+127}" font-family="DejaVu Sans" font-size="13" font-weight="bold" fill="#fff" text-anchor="middle">!</text>'
    s += f'<text x="{x+60}" y="{y+118}" font-family="DejaVu Sans" font-size="12" font-weight="bold" fill="{P["charcoal"]}">Screen wake error</text>'
    s += f'<text x="{x+60}" y="{y+136}" font-family="DejaVu Sans" font-size="10" fill="{P["charcoal"]}" opacity="0.7">state lost after resume</text>'
    s += f'<text x="{x+60}" y="{y+156}" font-family="DejaVu Sans" font-size="10" fill="{P["charcoal"]}" opacity="0.7">(E-0412 · sample data)</text>'
    s += f'<rect x="{x+14}" y="{y+226}" width="{w-28}" height="40" rx="8" fill="{P["charcoal_sh"]}"/>'
    s += f'<text x="{x+w/2}" y="{y+251}" font-family="DejaVu Sans" font-size="11.5" fill="#fff" text-anchor="middle">Reproduce again</text>'
    s += f'<rect x="{x+14}" y="{y+276}" width="{w-28}" height="40" rx="8" fill="#fff" stroke="{P["charcoal"]}" stroke-width="1.4"/>'
    s += f'<text x="{x+w/2}" y="{y+301}" font-family="DejaVu Sans" font-size="11.5" fill="{P["charcoal"]}" text-anchor="middle">Save next step</text>'
    return s

def ui_run(x, y, w, h):
    s = f'<text x="{x+16}" y="{y+36}" font-family="DejaVu Sans" font-size="18" font-weight="bold" fill="{P["charcoal"]}">Run</text>'
    s += f'<circle cx="{x+w/2}" cy="{y+130}" r="62" fill="none" stroke="{P["cream_sh"]}" stroke-width="12"/>'
    s += f'<path d="M {x+w/2} {y+68} A 62 62 0 1 1 {x+w/2-52} {y+162}" fill="none" stroke="{P["orange"]}" stroke-width="12" stroke-linecap="round"/>'
    s += f'<text x="{x+w/2}" y="{y+128}" font-family="DejaVu Sans" font-size="28" font-weight="bold" fill="{P["charcoal"]}" text-anchor="middle">5.0</text>'
    s += f'<text x="{x+w/2}" y="{y+148}" font-family="DejaVu Sans" font-size="11" fill="{P["charcoal"]}" text-anchor="middle" opacity="0.65">km planned</text>'
    s += f'<text x="{x+22}" y="{y+232}" font-family="DejaVu Sans" font-size="11.5" fill="{P["charcoal"]}">Today · easy pace</text>'
    s += f'<text x="{x+22}" y="{y+252}" font-family="DejaVu Sans" font-size="11.5" fill="{P["charcoal"]}" opacity="0.7">No streak pressure</text>'
    return s

# ---- row 1: three UI screens
b.append(L.text(60, 172, "SMARTPHONE — UNBRANDED DEVICE · PERSONAL APP UI (working label “Dayframe”, TEMPORARY)", 20, P["charcoal"], "bold"))
b.append(L.text(60, 196, "Manually typeset. Fictional sample data only — no real contacts, addresses, or private notifications (doc 45 §4, doc 51 §4).", 13, P["charcoal"], "normal", opacity=0.7))
b.append(phone(70, 218, 400, 760, ui_today))
b.append(phone(500, 218, 400, 760, ui_build))
b.append(phone(930, 218, 400, 760, ui_bug))
for cx,cap in [(270,"E1 · Today module"),(700,"E2 · Build module"),(1130,"E3 · Build — bug screen (Panel 06)")]:
    b.append(L.text(cx, 1012, cap, 15, P["charcoal"], "bold", "middle"))

# ---- row 2: props
b.append(L.text(60, 1070, "PROPS — UNBRANDED, CONSISTENT DESIGN", 20, P["charcoal"], "bold"))

# running watch
b.append(f'<g transform="translate(1430,1120)">')
b.append(f'<rect x="0" y="20" width="52" height="150" rx="20" fill="{P["charcoal"]}" stroke="{INK}" stroke-width="2.4"/>')
b.append(f'<rect x="-6" y="34" width="64" height="64" rx="14" fill="{P["charcoal_sh"]}" stroke="{INK}" stroke-width="2.4"/>')
b.append(f'<text x="26" y="72" font-family="DejaVu Sans" font-size="17" font-weight="bold" fill="{P["cream"]}" text-anchor="middle">5.0</text>')
b.append(f'<text x="26" y="88" font-family="DejaVu Sans" font-size="10" fill="{P["cream"]}" text-anchor="middle">km</text>')
b.append(f'<rect x="46" y="52" width="8" height="16" rx="3" fill="{P["charcoal"]}" stroke="{INK}" stroke-width="2"/>')
b.append(f'</g>')
b.append(L.text(1440, 1340, "E4 · Running watch", 14, P["charcoal"], "bold", "middle"))
b.append(L.text(1440, 1358, "(simple, unbranded)", 11.5, P["charcoal"], "normal", "middle", 0.7))

# barber tools: comb, scissors, clipper
b.append('<g transform="translate(1560,1120)">')
# comb
b.append(f'<g transform="translate(0,0)"><rect x="0" y="0" width="120" height="16" rx="5" fill="{P["tan"]}" stroke="{INK}" stroke-width="2.2"/>' + "".join(f'<line x1="{10+i*11}" y1="16" x2="{10+i*11}" y2="38" stroke="{INK}" stroke-width="2.4"/>' for i in range(10)) + '</g>')
# scissors
b.append(f'<g transform="translate(0,58)"><path d="M 0,0 L 96,30 L 96,38 Z" fill="#C9CCD2" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
         f'<path d="M 0,44 L 96,18 L 96,10 Z" fill="#DCDFE4" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>'
         f'<circle cx="104" cy="18" r="10" fill="none" stroke="{INK}" stroke-width="5"/><circle cx="104" cy="42" r="10" fill="none" stroke="{INK}" stroke-width="5"/>'
         f'<circle cx="78" cy="29" r="3" fill="{INK}"/></g>')
# clipper
b.append(f'<g transform="translate(0,112)"><rect x="0" y="6" width="104" height="34" rx="12" fill="{P["charcoal"]}" stroke="{INK}" stroke-width="2.2"/>'
         f'<rect x="108" y="2" width="18" height="42" rx="3" fill="{P["tan"]}" stroke="{INK}" stroke-width="2.2"/>' + "".join(f'<line x1="{110+i*4}" y1="4" x2="{110+i*4}" y2="42" stroke="{INK}" stroke-width="1.2"/>' for i in range(5)) + '</g>')
b.append('</g>')
b.append(L.text(1650, 1340, "E5 · Barber tools", 14, P["charcoal"], "bold", "middle"))
b.append(L.text(1650, 1358, "comb · scissors · clipper", 11.5, P["charcoal"], "normal", "middle", 0.7))

# running shoes
b.append('<g transform="translate(1800,1140)">')
b.append(f'<path d="M 0,60 Q 6,20 50,22 Q 80,26 112,48 Q 150,60 160,78 Q 160,96 146,98 L 14,98 Q -4,94 0,60 Z" fill="{P["orange"]}" stroke="{INK}" stroke-width="2.6"/>')
b.append(f'<path d="M 6,84 Q 80,96 154,80" fill="none" stroke="{P["cream"]}" stroke-width="9" stroke-linecap="round"/>')
b.append(f'<path d="M 52,28 q 18,10 40,26 q 16,10 26,26" fill="none" stroke="{P["charcoal"]}" stroke-width="3" opacity="0.55"/>')
b.append(f'<line x1="58" y1="40" x2="80" y2="34" stroke="{INK}" stroke-width="2.4"/><line x1="66" y1="52" x2="92" y2="44" stroke="{INK}" stroke-width="2.4"/><line x1="76" y1="64" x2="104" y2="54" stroke="{INK}" stroke-width="2.4"/>')
b.append('</g>')
b.append(L.text(1890, 1340, "E6 · Running shoes", 14, P["charcoal"], "bold", "middle"))
b.append(L.text(1890, 1358, "generic · functional · used look", 11.5, P["charcoal"], "normal", "middle", 0.7))

# bag
b.append('<g transform="translate(2070,1120)">')
b.append(f'<path d="M 20,40 Q 20,8 62,8 Q 104,8 104,40" fill="none" stroke="{INK}" stroke-width="6"/>')
b.append(f'<rect x="0" y="40" width="124" height="120" rx="16" fill="{P["green"]}" stroke="{INK}" stroke-width="2.6"/>')
b.append(f'<rect x="12" y="62" width="100" height="50" rx="8" fill="{P["green_sh"]}" stroke="{INK}" stroke-width="2"/>')
b.append(f'<rect x="48" y="78" width="28" height="16" rx="4" fill="{P["cream"]}" stroke="{INK}" stroke-width="2"/>')
b.append('</g>')
b.append(L.text(2140, 1340, "E7 · Everyday bag", 14, P["charcoal"], "bold", "middle"))
b.append(L.text(2140, 1358, "optional — only when needed", 11.5, P["charcoal"], "normal", "middle", 0.7))

# right column notes
nx = 1380
b.append(f'<rect x="{nx}" y="218" width="960" height="760" rx="16" fill="#fff" opacity="0.45" stroke="{P["charcoal"]}" stroke-width="1.4" stroke-opacity="0.35"/>')
notes = [
    ("E0 · PROP RULES", ""),
    ("", "One consistent generic device silhouette; no manufacturer logo."),
    ("", "Running watch: simple, unbranded, readable only in close-up."),
    ("", "Barber tools: comb, scissors, clipper; accurate, safely handled."),
    ("", "Running shoes: consistent generic design; never confused with everyday shoes."),
    ("", "Bag: optional, only where the scene requires it."),
    ("", ""),
    ("E8 · APP UI — MODULES (working name only)", ""),
    ("", "Today — competing commitments: work, run, project, rest."),
    ("", "Work / Craft — appointment blocks, task reminders."),
    ("", "Run — session plan, distance, effort, recovery."),
    ("", "Build — current task, next step, unresolved bug."),
    ("", "Personal — a short note, priority, reminder."),
    ("", ""),
    ("CONSTRAINTS", ""),
    ("", "No magic AI, holograms, or decorative analytics without narrative purpose."),
    ("", "The app helps him SEE his life; it never solves his life."),
    ("", "All visible text is typeset manually and proofread."),
    ("", "“Dayframe” is a TEMPORARY label — not cleared, not canon."),
    ("", "Panel 06: bug is understandable but not visually overcomplicated."),
    ("", "Panel 08: next-step note + app closed — not a miraculously completed task."),
]
yy = 262
for head, line in notes:
    if head:
        b.append(L.text(nx+30, yy, head, 16, P["charcoal"], "bold")); yy += 30
    if line:
        b.append(L.text(nx+34, yy, "•  " + line, 13.5, P["charcoal"], "normal", opacity=0.85)); yy += 30

b.append(L.text(60, H-20, "Provisional production reference. No unapproved real-world brand logos. UI text manually typeset in this vector build (doc 49 §5 metadata: cost 0 credits).", 13.5, P["charcoal"], "normal", opacity=0.65))

svg = L.svg_doc(W, H, "".join(b), P["bg"])
out = "../04_COSTUME_AND_PROPS/MAEVIRO_MS_E_PROPS_UI_v001.png"
to_png(svg, out, 2000)
print("built", out)
