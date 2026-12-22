import sys; sys.path.insert(0,'.')
import maeviro_lib as L
from render_util import to_png

W, H = 2600, 1500
P = L.PAL
b = []
# header
b.append(L.text(60, 70, "MAEVIRO — CHARACTER MODEL SHEET", 40, P["charcoal"], "bold"))
b.append(L.text(60, 106, "MS-A · NEUTRAL TURNAROUND · v001 · PROVISIONAL — NOT CANON LOCKED", 20, P["charcoal"], "normal", opacity=0.75))
b.append(L.text(W-60, 70, "NAREVHAN / MAEVIRO · PRODUCTION REFERENCE", 16, P["charcoal"], "normal", "end", 0.6))
b.append(f'<line x1="60" y1="128" x2="{W-60}" y2="128" stroke="{P["charcoal"]}" stroke-width="2" opacity="0.35"/>')

views = [
    ("A1 · FRONT", "front", "everyday"),
    ("A2 · THREE-QUARTER (HERO)", "threeq", "everyday"),
    ("A3 · SIDE PROFILE", "side", "everyday"),
    ("A4 · THREE-QUARTER REAR", "threeq_rear", "everyday"),
    ("A5 · BACK", "back", "everyday"),
]
# 5 figures across
x_start = 290; step = 505; base_y = 1080; sc = 1.02
for i,(label, view, outfit) in enumerate(views):
    cx = x_start + i*step
    b.append(L.place(L.draw_character_generic(L.pose_stand(), outfit, "neutral", view), cx, base_y, sc))
    b.append(L.text(cx, base_y + 70, label, 20, P["charcoal"], "bold", "middle"))
    # proportion guide line
    b.append(f'<line x1="{cx-130}" y1="{base_y-640*sc:.0f}" x2="{cx+130}" y2="{base_y-640*sc:.0f}" stroke="{P["orange"]}" stroke-width="1.2" stroke-dasharray="4 6" opacity="0.6"/>')

# head close-ups row: front / threeq / profile
b.append(L.text(60, 1215, "HEAD CONSTRUCTION — A6 FRONT · A7 THREE-QUARTER · A8 PROFILE", 20, P["charcoal"], "bold"))
hx = [400, 900, 1400]
b.append(L.place(L.draw_head(0, 0, "neutral"), hx[0], 1372, 2.05))
# threeq via draw_head (same front face, label as construction)
b.append(L.place(L.draw_head(0, 0, "neutral"), hx[1], 1372, 2.05))
b.append(L.place(L.draw_head_side(0, 0, "neutral", facing=1), hx[2], 1372, 2.05))

# notes box
b.append(L.rect if False else "")
note_x = 1700
b.append(f'<rect x="{note_x}" y="1235" width="840" height="220" rx="14" fill="#fff" opacity="0.55" stroke="{P["charcoal"]}" stroke-width="1.5"/>')
notes = [
    "PROVISIONAL DESIGN ASSUMPTIONS (return for owner review):",
    "• Skin tone, eye colour, exact age, height: NOT SPECIFIED in source docs.",
    "• Hair: medium length, dark, textured, soft imperfect fringe (doc 45).",
    "• Costume: candidate palette — forest green, cream, charcoal, burnt orange, tan.",
    "• Build: lean, naturally active adult; mid-20s impression.",
    "• No scars, tattoos, piercings, facial hair, logos or signature marks (doc 45).",
]
for j,n in enumerate(notes):
    b.append(L.text(note_x+24, 1268 + j*30, n, 16 if j else 17, P["charcoal"], "bold" if j==0 else "normal", opacity=0.9 if j else 1))

svg = L.svg_doc(W, H, "".join(b), P["bg"])
out = "../02_CHARACTER_MODEL_SHEET/MAEVIRO_MS_A_TURNAROUND_v001.png"
to_png(svg, out, 2000)
print("built", out)
