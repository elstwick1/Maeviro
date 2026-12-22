import sys; sys.path.insert(0,'.')
import maeviro_lib as L
from render_util import to_png

W, H = 2400, 1500
P = L.PAL
b = []
b.append(L.text(60, 70, "MAEVIRO — CHARACTER MODEL SHEET", 40, P["charcoal"], "bold"))
b.append(L.text(60, 106, "MS-D · ACTION & GESTURE SHEET · v001 · PROVISIONAL — NOT CANON LOCKED", 20, P["charcoal"], "normal", opacity=0.75))
b.append(f'<line x1="60" y1="128" x2="{W-60}" y2="128" stroke="{P["charcoal"]}" stroke-width="2" opacity="0.35"/>')

cells = [
    ("D1 · PHONE / SCHEDULE", "standing with phone, checking schedule", L.pose_phone(), "everyday", "neutral", ("phone_hand",)),
    ("D2 · WARM-UP / TIE SHOES", "tying shoes & warming up", L.pose_tie_shoe(), "running", "focus", ()),
    ("D3 · THE MILES", "mid-run, credible recreational pace", L.pose_run("pass"), "running", "effort", ()),
    ("D4 · POST-RUN RECOVERY", "hands on knees, breathing, small recovery", L.pose_recover(), "running", "relief", ()),
    ("D5 · THE CRAFT", "barber at work; hand & tool grip visible", L.pose_barber(), "work", "focus", ("tool", "comb")),
    ("D6 · ACTIVE LISTENING", "listening to a customer or friend", L.pose_listen(), "work", "listen", ()),
    ("D7 · THE BUILD", "seated at desk, testing an app", L.pose_sit_phone(), "everyday", "curious", ("phone_hand",)),
    ("D8 · CHOOSE REST", "placing phone down and choosing to rest", L.pose_put_phone_down(), "rest", "fatigue", ("phone_down",)),
]

cols = 4; cw = 580; x0 = 55; y0 = 150; ch = 650
for i,(title, note, pose, outfit, face, props) in enumerate(cells):
    r = i // cols; c = i % cols
    cx = x0 + c*cw; cy = y0 + r*ch
    b.append(f'<rect x="{cx+6}" y="{cy}" width="{cw-26}" height="{ch-24}" rx="16" fill="#fff" opacity="0.45" stroke="{P["charcoal"]}" stroke-width="1.4" stroke-opacity="0.35"/>')
    b.append(L.text(cx+22, cy+34, title, 17, P["charcoal"], "bold"))
    b.append(L.text(cx+22, cy+58, note, 12.5, P["charcoal"], "normal", opacity=0.75))
    # chair for seated poses
    extra = ""
    if "seated" in note or "placing phone" in note:
        extra = f'<g transform="translate(0,0)"><rect x="-86" y="-300" width="16" height="300" rx="4" fill="{P["tan"]}" stroke="{L.INK}" stroke-width="2.4"/>' \
                f'<rect x="-86" y="-300" width="170" height="18" rx="4" fill="{P["tan"]}" stroke="{L.INK}" stroke-width="2.4"/>' \
                f'<rect x="60" y="-286" width="16" height="286" rx="4" fill="{P["tan"]}" stroke="{L.INK}" stroke-width="2.4"/></g>'
    b.append(L.place(L.draw_character(pose, outfit, face, props, behind=extra), cx + (cw-26)/2, cy + ch - 62, 0.68))

b.append(L.text(60, H-22, "Poses follow the three identity pillars: THE CRAFT (D5,D6) · THE MILES (D2,D3,D4) · THE BUILD (D1,D7,D8). Body mechanics kept plausible; no superhero exaggeration (doc 45 §3.2, §4).", 14, P["charcoal"], "normal", opacity=0.65))

svg = L.svg_doc(W, H, "".join(b), P["bg"])
out = "../03_EXPRESSIONS_AND_POSES/MAEVIRO_MS_D_ACTION_POSES_v001.png"
to_png(svg, out, 2000)
print("built", out)
