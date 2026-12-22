import sys; sys.path.insert(0,'.')
import maeviro_lib as L
from render_util import to_png

W, H = 2400, 1380
P = L.PAL; INK = L.INK
b = []
b.append(L.text(60, 70, "MAEVIRO — CHARACTER MODEL SHEET", 40, P["charcoal"], "bold"))
b.append(L.text(60, 106, "MS-F · COLOUR & LIGHTING EXPLORATION · v001 · PROVISIONAL — NOT CANON LOCKED", 20, P["charcoal"], "normal", opacity=0.75))
b.append(f'<line x1="60" y1="128" x2="{W-60}" y2="128" stroke="{P["charcoal"]}" stroke-width="2" opacity="0.35"/>')

# palette swatches
b.append(L.text(60, 172, "CANDIDATE PALETTE (not locked brand colours)", 18, P["charcoal"], "bold"))
sw = [("Forest green","#23463B"),("Warm cream","#E8DDC7"),("Burnt orange","#C66A43"),("Charcoal","#30343A"),("Warm tan","#B68B63")]
for i,(n,h) in enumerate(sw):
    x = 60 + i*260
    b.append(f'<rect x="{x}" y="190" width="235" height="72" rx="12" fill="{h}" stroke="{INK}" stroke-width="2"/>')
    b.append(L.text(x, 292, n, 14, P["charcoal"], "bold"))
    b.append(L.text(x, 312, h, 13, P["charcoal"], "normal", opacity=0.7))

# four lighting tests
tests = [
    dict(key="morning", title="L1 · MORNING WINDOW LIGHT",
         sub="warm cream highlights, restrained cool shadows",
         bg="#F3E8D3", floor="#E4D3B8", tint="rgba(255,225,180,0.18)", shadow="rgba(70,90,120,0.18)",
         lightpos=(200,180), outfit="everyday", pose="stand", face="neutral"),
    dict(key="day", title="L2 · OUTDOOR RUN — NATURAL DAYLIGHT",
         sub="realistic skin & fabric values; stable material colours",
         bg="#CFE0E8", floor="#B9CBC9", tint="rgba(255,255,255,0.06)", shadow="rgba(40,60,80,0.16)",
         lightpos=(900,90), outfit="running", pose="run", face="effort"),
    dict(key="shop", title="L3 · BARBERSHOP — PRACTICAL WARM INTERIOR",
         sub="warm interior light; tool/material contrast stays clear",
         bg="#3A2F29", floor="#4A3B32", tint="rgba(255,180,110,0.22)", shadow="rgba(0,0,0,0.35)",
         lightpos=(530,280), outfit="work", pose="barber", face="focus"),
    dict(key="night", title="L4 · NIGHT WORKSPACE",
         sub="low-key warm lamp + readable screen light; NO neon cyberpunk",
         bg="#1E2228", floor="#252A31", tint="rgba(255,190,120,0.18)", shadow="rgba(0,0,0,0.4)",
         lightpos=(520,300), outfit="everyday", pose="sit_phone", face="fatigue"),
]
cw = 555; x0 = 60; y0 = 425; ch = 860
for i,t in enumerate(tests):
    cx = x0 + i*cw
    b.append(f'<g>')
    # frame
    b.append(f'<clipPath id="clip{i}"><rect x="{cx}" y="{y0}" width="{cw-28}" height="{ch}" rx="18"/></clipPath>')
    b.append(f'<g clip-path="url(#clip{i})">')
    b.append(f'<rect x="{cx}" y="{y0}" width="{cw-28}" height="{ch}" fill="{t["bg"]}"/>')
    b.append(f'<rect x="{cx}" y="{y0+ch-170}" width="{cw-28}" height="170" fill="{t["floor"]}"/>')
    if t["key"] == "morning":
        b.append(f'<rect x="{cx+30}" y="{y0+40}" width="150" height="230" rx="8" fill="#FBEFD6" opacity="0.9"/>')
    if t["key"] == "shop":
        b.append(f'<rect x="{cx+40}" y="{y0+50}" width="150" height="70" rx="10" fill="#F2C67F" opacity="0.55"/>')
        b.append(f'<circle cx="{cx+120}" cy="{y0+120}" r="26" fill="#FFD79B" opacity="0.75"/>')
    if t["key"] == "night":
        b.append(f'<rect x="{cx+60}" y="{y0+300}" width="110" height="90" rx="10" fill="#E9C98E" opacity="0.55"/>')
        b.append(f'<rect x="{cx+60}" y="{y0+300}" width="110" height="26" rx="10" fill="#FFE1A8" opacity="0.75"/>')
    # figure
    if t["pose"] == "sit_phone":
        pose = L.pose_sit_phone()
        behind = f'<rect x="-90" y="-300" width="180" height="18" rx="4" fill="#7A5A44" stroke="{INK}" stroke-width="2.4"/>'
        fig = L.draw_character(pose, t["outfit"], t["face"], ("phone_hand",), behind=behind, ground=False)
        b.append(L.place(fig, cx + (cw-28)/2, y0 + ch - 100, 0.82))
    else:
        pose = {"stand": L.pose_stand, "run": L.pose_run, "barber": L.pose_barber}[t["pose"]]()
        fig = L.draw_character(pose, t["outfit"], t["face"], ground=True)
        b.append(L.place(fig, cx + (cw-28)/2, y0 + ch - 150, 0.80))
    # light tint overlay
    b.append(f'<rect x="{cx}" y="{y0}" width="{cw-28}" height="{ch}" fill="{t["tint"]}"/>')
    b.append(f'<ellipse cx="{cx+cw/2-14}" cy="{y0+ch-150}" rx="120" ry="14" fill="{t["shadow"]}"/>')
    b.append('</g>')
    b.append(f'<rect x="{cx}" y="{y0}" width="{cw-28}" height="{ch}" rx="18" fill="none" stroke="{INK}" stroke-width="2.4"/>')
    b.append('</g>')
    b.append(L.text(cx+18, y0-26, t["title"], 17, P["charcoal"], "bold"))
    b.append(L.text(cx+18, y0-6, t["sub"], 12.5, P["charcoal"], "normal", opacity=0.75))

b.append(L.text(60, H-16, "Character design stays identical across all lighting states (same hair, clothing, proportions). Lighting/grading must not shift skin tone, costume hue or prop colour unpredictably (doc 51 §5).", 13, P["charcoal"], "normal", opacity=0.65))

svg = L.svg_doc(W, H, "".join(b), P["bg"])
out = "../02_CHARACTER_MODEL_SHEET/MAEVIRO_MS_F_COLOUR_LIGHTING_v001.png"
to_png(svg, out, 2000)
print("built", out)
