import sys; sys.path.insert(0,'.')
import maeviro_lib as L
from render_util import to_png

W, H = 2200, 1500
P = L.PAL
b = []
b.append(L.text(60, 70, "MAEVIRO — CHARACTER MODEL SHEET", 40, P["charcoal"], "bold"))
b.append(L.text(60, 106, "MS-B · FACIAL EXPRESSION SHEET · v001 · PROVISIONAL — NOT CANON LOCKED", 20, P["charcoal"], "normal", opacity=0.75))
b.append(f'<line x1="60" y1="128" x2="{W-60}" y2="128" stroke="{P["charcoal"]}" stroke-width="2" opacity="0.35"/>')

cells = [
    ("neutral", "B0 · ATTENTIVE NEUTRAL", "default; slight warmth, not a permanent smile"),
    ("greet", "B1 · WARM GREETING", "relaxed eyes, small genuine smile"),
    ("focus", "B2 · FOCUSED CRAFT", "eyes track a detail; controlled concentration"),
    ("effort", "B3 · RUNNING EFFORT", "breathing visible; determined, not heroic"),
    ("curious", "B4 · BUILDER CURIOSITY", "eyes narrow slightly at a problem; spark of interest"),
    ("frust", "B5 · CONTAINED FRUSTRATION", "irritation held in; jaw set; not explosive"),
    ("awkward", "B6 · AWKWARDNESS", "brief eye movement, uneven smile"),
    ("disappoint", "B7 · QUIET DISAPPOINTMENT", "restrained; no melodrama"),
    ("relief", "B8 · EARNED RELIEF", "shoulders soften; modest smile"),
    ("listen", "B9 · ACTIVE LISTENING", "attentive, patient, gives space"),
    ("fatigue", "B10 · FATIGUE", "heavy eyelids, slower posture; not sadness"),
    ("determine", "B11 · QUIET DETERMINATION", "set jaw; decided, not aggressive"),
]

cols = 4; cw = 505; ch = 400
x0 = 70; y0 = 155
for i,(expr, title, note) in enumerate(cells):
    r = i // cols; c = i % cols
    cx = x0 + c*cw; cy = y0 + r*ch
    b.append(f'<rect x="{cx}" y="{cy}" width="{cw-20}" height="{ch-20}" rx="16" fill="#fff" opacity="0.45" stroke="{P["charcoal"]}" stroke-width="1.4" stroke-opacity="0.35"/>')
    b.append(L.place(L.draw_head(0, 0, expr), cx + (cw-20)/2, cy + 232, 1.52))
    b.append(L.text(cx + 20, cy + 40, title, 17, P["charcoal"], "bold"))
    b.append(L.text(cx + 20, cy + (ch-20) - 34, note, 12.5, P["charcoal"], "normal", opacity=0.75))

b.append(L.text(70, H-28, "All expressions use the same head construction and hair mass as MS-A (A6–A8). Exaggerated comedy faces avoided per doc 45 §4.", 14, P["charcoal"], "normal", opacity=0.65))

svg = L.svg_doc(W, H, "".join(b), P["bg"])
out = "../03_EXPRESSIONS_AND_POSES/MAEVIRO_MS_B_EXPRESSIONS_v001.png"
to_png(svg, out, 1800)
print("built", out)
