import sys; sys.path.insert(0,'.')
import maeviro_lib as L
from render_util import to_png

W, H = 2200, 1250
P = L.PAL
b = []
b.append(L.text(60, 70, "MAEVIRO — CHARACTER MODEL SHEET", 40, P["charcoal"], "bold"))
b.append(L.text(60, 106, "MS-C · OUTFIT SYSTEM (COSTUME EXPLORATION) · v001 · PROVISIONAL — NOT CANON LOCKED", 20, P["charcoal"], "normal", opacity=0.75))
b.append(f'<line x1="60" y1="128" x2="{W-60}" y2="128" stroke="{P["charcoal"]}" stroke-width="2" opacity="0.35"/>')

cells = [
    ("everyday", "C1 · EVERYDAY / BUILDER", ["Simple T-shirt (cream) + practical overshirt (forest green)", "Functional trousers (charcoal), everyday shoes (tan)", "Phone available but not permanently in hand"], "stand", "neutral"),
    ("work", "C2 · BARBERSHOP / WORK", ["Practical work shirt/overshirt, sleeves rolled", "Simple inner layer, functional trousers, comfortable shoes", "Apron only when the scene calls for it; no tool overload"], "barber", "focus"),
    ("running", "C3 · RUNNING", ["Functional running top (burnt orange) + shorts", "Plausibly used running shoes; simple unbranded watch", "Fit supports movement; recreational, not elite-athlete look"], "run", "effort"),
    ("rest", "C4 · REST / HOME", ["Simple relaxed clothing; softer posture", "No unnecessary accessories", "Face and hair remain identifiable without workwear"], "recover", "relief"),
]
cols=4; cw=535; x0=60
for i,(outfit,title,notes,posekey,face) in enumerate(cells):
    cx = x0 + i*cw
    b.append(f'<rect x="{cx+8}" y="155" width="{cw-30}" height="900" rx="18" fill="#fff" opacity="0.45" stroke="{P["charcoal"]}" stroke-width="1.4" stroke-opacity="0.35"/>')
    b.append(L.text(cx+30, 195, title, 19, P["charcoal"], "bold"))
    pose = {"stand": L.pose_stand, "barber": L.pose_barber, "run": L.pose_run, "recover": L.pose_recover}[posekey]()
    b.append(L.place(L.draw_character(pose, outfit, face), cx + cw/2 - 14, 880, 1.0))
    for j,n in enumerate(notes):
        # wrap roughly
        b.append(L.text(cx+28, 930 + j*34, "• " + n, 12.5, P["charcoal"], "normal", opacity=0.85))

b.append(L.text(70, H-30, "All four outfits belong to ONE coherent wardrobe for the same adult character (doc 49 MS-C / doc 51 §2). Colours are candidate palette — not locked brand colours.", 14, P["charcoal"], "normal", opacity=0.65))

svg = L.svg_doc(W, H, "".join(b), P["bg"])
out = "../04_COSTUME_AND_PROPS/MAEVIRO_MS_C_COSTUME_v001.png"
to_png(svg, out, 1800)
print("built", out)
