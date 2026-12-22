import sys; sys.path.insert(0,'.')
import maeviro_lib as L
from render_util import to_png

W, H = 2400, 1560
P = L.PAL; INK = L.INK
b = []
b.append(L.text(60, 66, "MAEVIRO — CHARACTER MODEL REFERENCE v0.1", 42, P["charcoal"], "bold"))
b.append(L.text(60, 104, "MS-G · CONSOLIDATED MASTER REFERENCE · PRODUCTION REFERENCE — NOT AUTOMATIC CANON APPROVAL", 19, P["charcoal"], "normal", opacity=0.8))
b.append(L.text(W-60, 66, "NAREVHAN / MAEVIRO", 17, P["charcoal"], "normal", "end", 0.6))
b.append(f'<line x1="60" y1="126" x2="{W-60}" y2="126" stroke="{P["charcoal"]}" stroke-width="2" opacity="0.4"/>')

# --- left: hero threeq large
b.append(f'<rect x="60" y="150" width="700" height="900" rx="20" fill="#fff" opacity="0.5" stroke="{INK}" stroke-width="2"/>')
b.append(L.text(90, 200, "PRIMARY HERO REFERENCE — A2 THREE-QUARTER FRONT", 18, P["charcoal"], "bold"))
b.append(L.place(L.draw_character_generic(L.pose_stand(), "everyday", "neutral", "threeq"), 410, 1010, 1.02))
b.append(L.text(90, 1020, "C1 Everyday / Builder · forest-green overshirt + cream tee · charcoal trousers", 13.5, P["charcoal"]))

# --- top right: 5-view strip
b.append(f'<rect x="790" y="150" width="1550" height="470" rx="20" fill="#fff" opacity="0.5" stroke="{INK}" stroke-width="2"/>')
b.append(L.text(820, 200, "TURNAROUND — A1 FRONT · A2 3/4 · A3 SIDE · A4 3/4 REAR · A5 BACK", 18, P["charcoal"], "bold"))
for i,(lab,view) in enumerate([("A1","front"),("A2","threeq"),("A3","side"),("A4","threeq_rear"),("A5","back")]):
    cx = 950 + i*285
    b.append(L.place(L.draw_character_generic(L.pose_stand(), "everyday", "neutral", view), cx, 580, 0.52))
    b.append(L.text(cx, 612, lab, 14, P["charcoal"], "bold", "middle"))

# --- mid right: outfits strip
b.append(f'<rect x="790" y="640" width="1550" height="410" rx="20" fill="#fff" opacity="0.5" stroke="{INK}" stroke-width="2"/>')
b.append(L.text(820, 690, "OUTFIT SYSTEM — ONE COHERENT WARDROBE", 18, P["charcoal"], "bold"))
outs = [("C1 EVERYDAY","everyday","stand","neutral"),("C2 WORK / CRAFT","work","barber","focus"),
        ("C3 RUNNING","running","run","effort"),("C4 REST / HOME","rest","recover","relief")]
for i,(lab,out,ps,face) in enumerate(outs):
    cx = 950 + i*365
    pose = {"stand":L.pose_stand,"barber":L.pose_barber,"run":L.pose_run,"recover":L.pose_recover}[ps]()
    b.append(L.place(L.draw_character(pose, out, face), cx, 992, 0.44))
    b.append(L.text(cx, 1032, lab, 13.5, P["charcoal"], "bold", "middle"))

# --- bottom: expressions + palette + rules
b.append(f'<rect x="60" y="1070" width="1250" height="440" rx="20" fill="#fff" opacity="0.5" stroke="{INK}" stroke-width="2"/>')
b.append(L.text(90, 1112, "EXPRESSION RANGE — MS-B (same head construction)", 18, P["charcoal"], "bold"))
exprs = ["neutral","greet","focus","effort","curious","frust","awkward","disappoint","relief","listen","fatigue","determine"]
for i,e in enumerate(exprs):
    r = i // 6; c = i % 6
    b.append(L.place(L.draw_head(0,0,e), 170 + c*195, 1240 + r*175, 0.72))

b.append(f'<rect x="1340" y="1070" width="1000" height="440" rx="20" fill="#fff" opacity="0.5" stroke="{INK}" stroke-width="2"/>')
b.append(L.text(1370, 1112, "LOCKED-FOR-PRODUCTION RULES (provisional pass)", 18, P["charcoal"], "bold"))
rules = [
    "Hair: medium length, dark, naturally textured, soft imperfect fringe.",
    "Face: mid-20s impression; youthful maturity — not teen, not rugged.",
    "Build: lean, naturally active adult — no bodybuilder or elite-athlete look.",
    "Eyes: warm, attentive; exact eye colour NOT SPECIFIED → provisional.",
    "Skin tone / exact age / height: NOT SPECIFIED → provisional, not canon.",
    "Costume: candidate palette — forest green, cream, burnt orange, charcoal, tan.",
    "Props: unbranded smartphone, unbranded running watch; no logos.",
    "Default expression: attentive neutral with a little warmth — not a fixed smile.",
    "Barber tools: comb, scissors, clipper — plausible, safe grip.",
    "App UI: manually typeset; fictional sample data; “Dayframe” TEMPORARY.",
    "No scars, tattoos, piercings, facial hair, signature marks (doc 45 §3.1).",
    "Warmth lives in behaviour and attention, not permanent smiling (doc 51 §6).",
]
for j,r in enumerate(rules):
    b.append(L.text(1374, 1150 + j*29, "•  " + r, 13.2, P["charcoal"], "normal", opacity=0.88))

# palette chips bottom
chips = [("#23463B","green"),("#E8DDC7","cream"),("#C66A43","orange"),("#30343A","charcoal"),("#B68B63","tan")]
for i,(h,n) in enumerate(chips):
    b.append(f'<rect x="{1372+i*188}" y="1500" width="176" height="0" fill="{h}"/>')

b.append(L.text(60, H-22, "MAEVIRO — CHARACTER MODEL REFERENCE v0.1 · Provisional production reference. Owner review status: NOT YET REVIEWED. Not canon locked (doc 51 §9). Generated vector/zero-credit path.", 13.5, P["charcoal"], "normal", opacity=0.65))

svg = L.svg_doc(W, H, "".join(b), P["bg"])
out = "../02_CHARACTER_MODEL_SHEET/MAEVIRO_MS_G_MASTER_REFERENCE_v001.png"
to_png(svg, out, 2000)
print("built", out)
