#!/usr/bin/env python3
"""
MAEVIRO - Visual production library (vector, zero-credit path).
Deterministic SVG construction of the provisional character model.
All visual details are PROVISIONAL production assumptions, not canon.
"""
import math, os, subprocess, tempfile

# ---------------------------------------------------------------- palette
INK = "#2B2A2E"
PAL = {
    "cream":    "#E8DDC7",   # candidate palette (doc 49/51) - not locked
    "cream_sh": "#D8CBB0",
    "green":    "#23463B",
    "green_sh": "#1B382F",
    "orange":   "#C66A43",
    "orange_sh":"#A9552F",
    "charcoal": "#30343A",
    "charcoal_sh":"#24272C",
    "tan":      "#B68B63",
    "tan_sh":   "#9C7450",
    "skin":     "#D9A782",   # PROVISIONAL neutral warm skin tone
    "skin_sh":  "#C28F6C",
    "hair":     "#2E2C31",
    "hair_hi":  "#4C4752",
    "white":    "#F6F1E7",
    "bg":       "#F2EDE2",
}
FONT = "DejaVu Sans, sans-serif"

def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def svg_doc(w, h, body, bg=None):
    b = f'<rect x="0" y="0" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}">{b}{body}</svg>')

def text(x, y, s, size=14, fill=INK, weight="normal", anchor="start", opacity=1, family=FONT, spacing=None):
    sp = f' letter-spacing="{spacing}"' if spacing else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{family}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" opacity="{opacity}"{sp}>{esc(s)}</text>')

def _pt(x, y):
    return f"{x:.1f},{y:.1f}"

def poly(pts, fill, stroke=INK, sw=2.0, close=True):
    d = "M " + " L ".join(_pt(x, y) for x, y in pts) + (" Z" if close else "")
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'

def curve(d, fill, stroke=INK, sw=2.0, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>'

def limb(pts, w, fill, outline=INK, ow=2.4):
    d = "M " + " L ".join(_pt(x, y) for x, y in pts)
    return (f'<path d="{d}" fill="none" stroke="{outline}" stroke-width="{w+2*ow:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="none" stroke="{fill}" stroke-width="{w:.1f}" stroke-linecap="round" stroke-linejoin="round"/>')

def rrect(x, y, w, h, r, fill, stroke=INK, sw=2.0, extra=""):
    return (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" ry="{r}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>')

# ---------------------------------------------------------------- outfit recipes
OUTFITS = {
    "everyday": dict(
        top="cream", layer="green", sleeves="long", pants="charcoal",
        shoes="tan", shoe_sole="cream", watch=False, apron=False, shorts=False,
        name="C1 Everyday / Builder"),
    "work": dict(
        top="cream", layer="green", sleeves="rolled", pants="charcoal",
        shoes="charcoal", shoe_sole="charcoal_sh", watch=False, apron=True, shorts=False,
        name="C2 Barber / Work"),
    "running": dict(
        top="orange", layer=None, sleeves="short", pants="charcoal",
        shoes="orange", shoe_sole="cream", watch=True, apron=False, shorts=True,
        name="C3 Running"),
    "work_open": dict(
        top="cream", layer="green", sleeves="rolled", pants="charcoal",
        shoes="charcoal", shoe_sole="charcoal_sh", watch=False, apron=False, shorts=False,
        name="C2b Work / closed (apron removed)"),
    "rest": dict(
        top="cream", layer=None, sleeves="short", pants="tan",
        shoes="tan", shoe_sole="cream", watch=False, apron=False, shorts=False,
        name="C4 Rest / Home"),
}

# ---------------------------------------------------------------- poses
# Coordinate system: ground y=0, negative y is up. x positive = character's LEFT on screen? -> screen right.
def base_pose():
    return dict(
        hipL=(-26, -340), hipR=(26, -340),
        kneeL=(-30, -190), kneeR=(30, -190),
        ankL=(-32, -45), ankR=(32, -45),
        footL=(-46, -8), footR=(46, -8),           # toe direction point
        shdL=(-58, -545), shdR=(58, -545),
        elbL=(-70, -415), elbR=(70, -415),
        wriL=(-78, -290), wriR=(78, -290),
        head=(0, -625), tilt=0.0, lean=0.0,
        torso_dx=0.0,
    )

def pose_stand():
    return base_pose()

def pose_phone():
    p = base_pose()
    p["elbR"] = (74, -420); p["wriR"] = (50, -470)
    p["elbL"] = (-68, -415); p["wriL"] = (-80, -300)
    return p

def pose_listen():
    p = base_pose()
    p["elbL"] = (-74, -410); p["wriL"] = (-74, -300)
    p["elbR"] = (72, -415); p["wriR"] = (76, -295)
    return p

def pose_warmup():
    p = base_pose()
    p["kneeL"] = (-40, -200); p["ankL"] = (-42, -60); p["footL"] = (-58, -22)
    p["kneeR"] = (34, -190); p["ankR"] = (36, -45); p["footR"] = (50, -8)
    p["elbL"] = (-70, -415); p["wriL"] = (-66, -300)
    p["elbR"] = (70, -415); p["wriR"] = (64, -300)
    return p

def pose_tie_shoe():
    p = base_pose()
    p["kneeL"] = (-46, -200); p["ankL"] = (-30, -70)
    p["kneeR"] = (40, -180); p["ankR"] = (36, -50); p["footR"] = (50, -10)
    # torso leans forward
    p["lean"] = -14.0
    p["head"] = (0, -600); p["tilt"] = 8
    p["elbR"] = (34, -360); p["wriR"] = (20, -250)
    p["elbL"] = (-30, -360); p["wriL"] = (-6, -255)
    return p

def pose_run(phase="pass"):
    p = base_pose()
    if phase == "pass":
        p["kneeL"] = (-34, -215); p["ankL"] = (-30, -70)
        p["kneeR"] = (42, -205); p["ankR"] = (18, -150); p["footR"] = (40, -138)
    else:
        p["kneeL"] = (-44, -220); p["ankL"] = (-52, -100)
        p["kneeR"] = (36, -195); p["ankR"] = (52, -50)
    p["lean"] = 7.0
    p["elbL"] = (-66, -430); p["wriL"] = (-38, -470)
    p["elbR"] = (68, -420); p["wriR"] = (92, -465)
    p["head"] = (0, -620)
    return p

def pose_recover():
    p = base_pose()
    p["lean"] = -12.0
    p["kneeL"] = (-34, -200); p["ankL"] = (-34, -55)
    p["kneeR"] = (36, -195); p["ankR"] = (40, -50)
    p["head"] = (0, -605); p["tilt"] = 12
    p["elbL"] = (-66, -420); p["wriL"] = (-26, -430)   # hand on knee-ish
    p["elbR"] = (66, -420); p["wriR"] = (30, -440)
    return p

def pose_barber():
    p = base_pose()
    p["kneeL"] = (-30, -190); p["kneeR"] = (30, -190)
    p["shdL"] = (-58, -545); p["shdR"] = (58, -545)
    p["elbR"] = (74, -460); p["wriR"] = (86, -380)     # holding tool at head height of client
    p["elbL"] = (-52, -440); p["wriL"] = (-22, -430)
    p["head"] = (0, -625)
    return p

def pose_sit():
    p = base_pose()
    # seated: hips at chair seat height
    p["hipL"] = (-26, -300); p["hipR"] = (26, -300)
    p["kneeL"] = (-34, -170); p["kneeR"] = (34, -170)
    p["ankL"] = (-38, -50); p["ankR"] = (38, -50)
    p["footL"] = (-50, -10); p["footR"] = (50, -10)
    p["shdL"] = (-56, -500); p["shdR"] = (56, -500)
    p["elbL"] = (-70, -400); p["elbR"] = (70, -400)
    p["wriL"] = (-58, -330); p["wriR"] = (58, -330)
    p["head"] = (0, -580)
    return p

def pose_sit_phone():
    p = pose_sit()
    p["elbR"] = (70, -390); p["wriR"] = (42, -420)
    p["elbL"] = (-64, -390); p["wriL"] = (-40, -350)
    return p

def pose_put_phone_down():
    p = pose_sit()
    p["elbR"] = (76, -380); p["wriR"] = (74, -300)
    p["elbL"] = (-66, -400); p["wriL"] = (-52, -330)
    return p

def pose_walk():
    p = base_pose()
    p["kneeL"] = (-38, -195); p["ankL"] = (-46, -55); p["footL"] = (-60, -18)
    p["kneeR"] = (34, -190); p["ankR"] = (36, -46); p["footR"] = (48, -8)
    p["elbL"] = (-68, -415); p["wriL"] = (-70, -295)
    p["elbR"] = (68, -420); p["wriR"] = (60, -310)
    return p

# ---------------------------------------------------------------- character

def _shade(c):
    return c

def hand(x, y, r=11, fill=None, flip=1):
    fill = fill or PAL["skin"]
    return (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{INK}" stroke-width="2.2"/>'
            + (f'<path d="M {x+flip*(r-2):.1f},{y-5:.1f} q {flip*7:.1f},3 {flip*3:.1f},8" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round"/>' if False else ""))

def draw_head(hx, hy, expr="neutral", do_back=False, hair_only=False, view="front"):
    """Head in a 3/4 front or front look. Returns svg string."""
    out = []
    # back hair mass
    out.append(curve(
        f"M {hx-43:.1f},{hy+22:.1f} C {hx-54:.1f},{hy-28:.1f} {hx-32:.1f},{hy-60:.1f} {hx:.1f},{hy-60:.1f} "
        f"C {hx+32:.1f},{hy-60:.1f} {hx+54:.1f},{hy-28:.1f} {hx+43:.1f},{hy+22:.1f} "
        f"C {hx+46:.1f},{hy+54:.1f} {hx+34:.1f},{hy+72:.1f} {hx+22:.1f},{hy+68:.1f} "
        f"C {hx+18:.1f},{hy+50:.1f} {hx+16:.1f},{hy+30:.1f} {hx+14:.1f},{hy+18:.1f} "
        f"L {hx-14:.1f},{hy+18:.1f} C {hx-16:.1f},{hy+30:.1f} {hx-18:.1f},{hy+50:.1f} {hx-22:.1f},{hy+68:.1f} "
        f"C {hx-34:.1f},{hy+72:.1f} {hx-46:.1f},{hy+54:.1f} {hx-43:.1f},{hy+22:.1f} Z",
        PAL["hair"]))
    if hair_only:
        return "".join(out)
    # ears
    out.append(f'<ellipse cx="{hx-33:.1f}" cy="{hy+8:.1f}" rx="6" ry="9" fill="{PAL["skin"]}" stroke="{INK}" stroke-width="2"/>')
    out.append(f'<ellipse cx="{hx+33:.1f}" cy="{hy+8:.1f}" rx="6" ry="9" fill="{PAL["skin"]}" stroke="{INK}" stroke-width="2"/>')
    # face
    out.append(curve(
        f"M {hx-31:.1f},{hy-12:.1f} C {hx-33:.1f},{hy+10:.1f} {hx-26:.1f},{hy+36:.1f} {hx-10:.1f},{hy+44:.1f} "
        f"C {hx+2:.1f},{hy+50:.1f} {hx+16:.1f},{hy+46:.1f} {hx+24:.1f},{hy+32:.1f} "
        f"C {hx+31:.1f},{hy+20:.1f} {hx+33:.1f},{hy+4:.1f} {hx+31:.1f},{hy-12:.1f} Z",
        PAL["skin"]))
    # neck shadow
    out.append(f'<path d="M {hx-12:.1f},{hy+40:.1f} q 12,10 24,0 l 0,10 q -12,8 -24,0 z" fill="{PAL["skin_sh"]}" stroke="none"/>')
    # eyes / brows by expression
    ex = {"neutral": 1.0, "greet": 0.9, "focus": 0.8, "effort": 0.75, "curious": 1.0,
          "frust": 0.8, "awkward": 0.95, "disappoint": 0.8, "relief": 0.85, "listen": 0.95,
          "fatigue": 0.55, "smile": 0.9, "happy": 0.75, "determine": 0.85, "reflect": 0.7}
    eo = ex.get(expr, 1.0)
    for sx in (-1, 1):
        cx = hx + sx * 13
        cy = hy + 5
        out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="6.2" ry="{7.6*eo:.1f}" fill="{PAL["white"]}" stroke="{INK}" stroke-width="2"/>')
        out.append(f'<ellipse cx="{cx}" cy="{cy+0.6:.1f}" rx="3.9" ry="{5.4*eo:.1f}" fill="#4A3A2C"/>')
        out.append(f'<circle cx="{cx-1.4:.1f}" cy="{cy-1.8:.1f}" r="1.3" fill="#fff"/>')
        # upper lid
        out.append(f'<path d="M {cx-7:.1f},{cy-3*eo-2:.1f} q 7,-4 14,0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    # brows
    by = hy - 12
    if expr in ("frust", "determine"):
        out.append(f'<path d="M {hx-22},{by-2} L {hx-8},{by+3}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
        out.append(f'<path d="M {hx+22},{by-2} L {hx+8},{by+3}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>')
    elif expr in ("curious", "awkward"):
        out.append(f'<path d="M {hx-21},{by+2} q 7,-4 14,0" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>')
        out.append(f'<path d="M {hx+8},{by-4} q 7,-4 14,0" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    elif expr in ("disappoint", "fatigue", "reflect"):
        out.append(f'<path d="M {hx-21},{by} q 7,3 14,2" stroke="{INK}" stroke-width="2.8" fill="none" stroke-linecap="round"/>')
        out.append(f'<path d="M {hx+21},{by} q -7,3 -14,2" stroke="{INK}" stroke-width="2.8" fill="none" stroke-linecap="round"/>')
    elif expr in ("greet", "relief", "smile", "happy"):
        out.append(f'<path d="M {hx-21},{by+2} q 7,-5 14,-1" stroke="{INK}" stroke-width="2.8" fill="none" stroke-linecap="round"/>')
        out.append(f'<path d="M {hx+21},{by+2} q -7,-5 -14,-1" stroke="{INK}" stroke-width="2.8" fill="none" stroke-linecap="round"/>')
    else:
        out.append(f'<path d="M {hx-21},{by+1} q 7,-3 14,0" stroke="{INK}" stroke-width="2.8" fill="none" stroke-linecap="round"/>')
        out.append(f'<path d="M {hx+21},{by+1} q -7,-3 -14,0" stroke="{INK}" stroke-width="2.8" fill="none" stroke-linecap="round"/>')
    # nose
    out.append(f'<path d="M {hx+1},{hy+10} q -4,7 1,9" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linecap="round"/>')
    # mouth
    my = hy + 26
    if expr in ("greet", "smile"):
        out.append(f'<path d="M {hx-8},{my-1} q 8,7 16,0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    elif expr == "happy":
        out.append(f'<path d="M {hx-10},{my-2} q 10,10 20,0 q -10,4 -20,0 Z" fill="{PAL["white"]}" stroke="{INK}" stroke-width="2.2" stroke-linejoin="round"/>')
    elif expr in ("frust", "determine"):
        out.append(f'<path d="M {hx-8},{my+1} q 8,-4 16,0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    elif expr in ("disappoint", "reflect"):
        out.append(f'<path d="M {hx-7},{my+1} q 7,2 14,0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    elif expr == "awkward":
        out.append(f'<path d="M {hx-9},{my+2} q 5,-5 9,0 q 4,5 9,-1" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    elif expr == "effort":
        out.append(f'<ellipse cx="{hx}" cy="{my+1}" rx="6" ry="4.5" fill="{PAL["charcoal"]}" stroke="{INK}" stroke-width="2"/>')
    elif expr == "relief":
        out.append(f'<path d="M {hx-8},{my} q 8,5 16,0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    elif expr == "fatigue":
        out.append(f'<path d="M {hx-7},{my+2} q 7,-2 14,0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    elif expr == "listen":
        out.append(f'<path d="M {hx-6},{my} q 6,3 12,0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    else:  # neutral / focus / curious
        out.append(f'<path d="M {hx-7},{my} q 7,2 14,0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    # expression marks
    if expr == "fatigue":
        out.append(f'<path d="M {hx-24},{hy+18} q 4,3 8,0" stroke="{INK}" stroke-width="1.6" fill="none" opacity="0.5"/>')
        out.append(f'<path d="M {hx+16},{hy+18} q 4,3 8,0" stroke="{INK}" stroke-width="1.6" fill="none" opacity="0.5"/>')
    if expr == "awkward":
        out.append(f'<path d="M {hx+26},{hy+16} q 3,6 0,9 q -3,-3 0,-9 Z" fill="{PAL["white"]}" stroke="{INK}" stroke-width="1.6"/>')
    if expr in ("effort", "frust"):
        out.append(f'<path d="M {hx-27},{hy+4} q 3,6 0,9 q -3,-3 0,-9 Z" fill="{PAL["white"]}" stroke="{INK}" stroke-width="1.6"/>')
    # fringe
    out.append(curve(
        f"M {hx-36:.1f},{hy-4:.1f} C {hx-38:.1f},{hy-40:.1f} {hx-20:.1f},{hy-52:.1f} {hx+2:.1f},{hy-52:.1f} "
        f"C {hx+24:.1f},{hy-52:.1f} {hx+38:.1f},{hy-38:.1f} {hx+36:.1f},{hy-4:.1f} "
        f"C {hx+31:.1f},{hy-22:.1f} {hx+24:.1f},{hy-28:.1f} {hx+16:.1f},{hy-14:.1f} "
        f"C {hx+11:.1f},{hy-27:.1f} {hx+3:.1f},{hy-27:.1f} {hx-3:.1f},{hy-15:.1f} "
        f"C {hx-9:.1f},{hy-28:.1f} {hx-19:.1f},{hy-26:.1f} {hx-25:.1f},{hy-11:.1f} "
        f"C {hx-30:.1f},{hy-16:.1f} {hx-34:.1f},{hy-12:.1f} {hx-36:.1f},{hy-4:.1f} Z",
        PAL["hair"]))
    # hair highlight
    out.append(f'<path d="M {hx-20:.1f},{hy-36:.1f} q 16,-10 34,-4" fill="none" stroke="{PAL["hair_hi"]}" stroke-width="4" stroke-linecap="round" opacity="0.8"/>')
    # side strands
    out.append(f'<path d="M {hx-35:.1f},{hy-8:.1f} q -6,18 -2,34 q 6,-14 6,-30 z" fill="{PAL["hair"]}" stroke="{INK}" stroke-width="2"/>')
    out.append(f'<path d="M {hx+35:.1f},{hy-8:.1f} q 6,18 2,34 q -6,-14 -6,-30 z" fill="{PAL["hair"]}" stroke="{INK}" stroke-width="2"/>')
    return "".join(out)

# ---------------------------------------------------------------- body

def _shoe(ank, toe, color, sole, scale=1.0):
    ax, ay = ank; tx, ty = toe
    cx = (ax + tx) / 2; cy = (ay + ty) / 2 + 4
    ang = math.degrees(math.atan2(ty - ay, tx - ax))
    rx = max(24, math.hypot(tx - ax, ty - ay) / 2 + 10)
    ry = 13 * scale
    return (f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({ang:.1f})">'
            f'<ellipse cx="0" cy="0" rx="{rx:.1f}" ry="{ry:.1f}" fill="{color}" stroke="{INK}" stroke-width="2.4"/>'
            f'<path d="M {-rx+4:.1f},{ry-3:.1f} Q 0,{ry+4:.1f} {rx-4:.1f},{ry-3:.1f}" fill="none" stroke="{sole}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M {-rx+8:.1f},-4 L {rx-8:.1f},-4" stroke="{INK}" stroke-width="1.6" opacity="0.5"/></g>')

def _torso_path(p, pad=0):
    slx, sly = p["shdL"]; srx, sry = p["shdR"]
    hlx, hly = p["hipL"]; hrx, hry = p["hipR"]
    return (f"M {slx+6:.1f},{sly+2:.1f} C {slx+14:.1f},{sly-8:.1f} {slx+34:.1f},{sly-8:.1f} {slx+42:.1f},{sly-6:.1f} "
            f"L {srx-42:.1f},{sry-6:.1f} C {srx-34:.1f},{sry-8:.1f} {srx-14:.1f},{sry-8:.1f} {srx-6:.1f},{sry+2:.1f} "
            f"C {srx+2:.1f},{sry+18:.1f} {srx+2:.1f},{sry+50:.1f} {hrx+4:.1f},{hry-40:.1f} "
            f"C {hrx+8:.1f},{hry-12:.1f} {hrx+6:.1f},{hry+4:.1f} {hrx+4:.1f},{hry+16:.1f} "
            f"L {hlx-4:.1f},{hly+16:.1f} "
            f"C {hlx-4:.1f},{hly+2:.1f} {hlx-8:.1f},{hry-12:.1f} {hlx-4:.1f},{hry-40:.1f} "
            f"C {slx-2:.1f},{sly+50:.1f} {slx-2:.1f},{sly+18:.1f} {slx+6:.1f},{sly+2:.1f} Z")

def draw_body(pose, outfit="everyday", face="neutral", props=(), show_hair=True, extra=""):
    o = OUTFITS[outfit]
    p = pose
    out = []
    # ---- back hair (behind everything)
    hx, hy = p["head"]
    out.append(draw_head(hx, hy, face, hair_only=True))
    # ---- legs
    skin = PAL["skin"]
    for side in ("L", "R"):
        hip = p["hip" + side]; knee = p["knee" + side]; ank = p["ank" + side]; toe = p["foot" + side]
        # skin base leg
        out.append(limb([hip, knee, ank], 34 if o["shorts"] else 40, skin if o["shorts"] else PAL[o["pants"]]))
        if o["shorts"]:
            # shorts: cover upper thigh
            mid = (hip[0] + (knee[0]-hip[0])*0.62, hip[1] + (knee[1]-hip[1])*0.62)
            out.append(limb([hip, mid], 46, PAL[o["pants"]]))
        # shoe
        out.append(_shoe(ank, toe, PAL[o["shoes"]], PAL[o["shoe_sole"]]))
    # ---- torso
    out.append(curve(_torso_path(p), PAL[o["layer"]] if o["layer"] else PAL[o["top"]]))
    # shirt inner V
    if o["layer"]:
        slx, sly = p["shdL"]; srx, sry = p["shdR"]
        mx = (slx + srx) / 2; my = (sly + sry) / 2
        out.append(curve(f"M {mx-15:.1f},{my+8:.1f} L {mx:.1f},{my+62:.1f} L {mx+15:.1f},{my+8:.1f} Z", PAL[o["top"]], stroke=INK, sw=2))
    # ---- apron
    if o["apron"]:
        hlx, hly = p["hipL"]; hrx, hry = p["hipR"]
        slx, sly = p["shdL"]; srx, sry = p["shdR"]
        ax0 = slx + 18; ax1 = srx - 18
        out.append(curve(f"M {ax0:.1f},{sly+22:.1f} L {ax1:.1f},{sry+22:.1f} L {ax1+8:.1f},{hry+70:.1f} "
                         f"Q {ax0+10:.1f},{(hry+70+ (hip_l:=hly)+70)/2:.1f} {ax0-8:.1f},{hly+70:.1f} Z",
                         PAL["cream"], stroke=INK, sw=2.2))
        out.append(curve(f"M {ax0+12:.1f},{sly+22:.1f} L {ax0+6:.1f},{sly+2:.1f}", "none", stroke=INK, sw=5))
        out.append(curve(f"M {ax1-12:.1f},{sry+22:.1f} L {ax1-6:.1f},{sry+2:.1f}", "none", stroke=INK, sw=5))
        # pocket
        out.append(rrect(ax0 + 26, hly - 30, 46, 34, 6, PAL["cream_sh"], stroke=INK, sw=2))
    # ---- arms
    for side in ("L", "R"):
        shd = p["shd" + side]; elb = p["elb" + side]; wri = p["wri" + side]
        if o["sleeves"] == "long":
            c = PAL[o["layer"]] if o["layer"] else PAL[o["top"]]
            out.append(limb([shd, elb, wri], 30, c))
        elif o["sleeves"] == "rolled":
            out.append(limb([shd, elb], 32, PAL[o["layer"]] if o["layer"] else PAL[o["top"]]))
            out.append(limb([elb, wri], 24, skin))
        else:
            out.append(limb([shd, elb], 30, PAL[o["top"]]))
            out.append(limb([elb, wri], 24, skin))
        # hand
        out.append(hand(wri[0], wri[1], 11, skin))
    # watch on left wrist (outfit-driven)
    if o["watch"]:
        wx, wy = p["wriL"]
        ex, ey = p["elbL"]
        dx = wx + (wx - ex) * 0.10; dy = wy + (wy - ey) * 0.10
        ang = math.degrees(math.atan2(wy - ey, wx - ex)) + 90
        out.append(f'<g transform="translate({dx:.1f},{dy:.1f}) rotate({ang:.1f})">'
                   f'<rect x="-12" y="-5" width="24" height="10" rx="4" fill="{PAL["charcoal"]}" stroke="{INK}" stroke-width="2"/>'
                   f'<rect x="-8" y="-9" width="16" height="9" rx="3" fill="{PAL["charcoal_sh"]}" stroke="{INK}" stroke-width="2"/>'
                   f'<rect x="-5" y="-7" width="10" height="5" rx="1" fill="{PAL["orange"]}"/></g>')
    # ---- neck
    nx = hx; ny = hy + 34
    out.append(rrect(nx - 11, ny, 22, 30, 6, PAL["skin_sh"], stroke=INK, sw=2))
    # ---- head (front face)
    if show_hair:
        out.append(draw_head(hx, hy, face))
    # ---- props
    for pr in props:
        if pr == "phone_hand":
            wx, wy = p["wriR"]
            out.append(rrect(wx - 8, wy - 30, 26, 44, 5, PAL["charcoal"], stroke=INK, sw=2))
            out.append(rrect(wx - 4, wy - 25, 18, 32, 2, "#DCEAE2", stroke=INK, sw=1.4))
            out.append(f'<rect x="{wx-1:.1f}" y="{wy-22:.1f}" width="12" height="3" rx="1" fill="{PAL["green"]}"/>')
        if pr == "phone_down":
            wx, wy = p["wriR"]
            out.append(rrect(wx - 6, wy - 6, 34, 14, 4, PAL["charcoal"], stroke=INK, sw=2))
        if pr == "tool":
            wx, wy = p["wriR"]
            out.append(f'<g transform="translate({wx:.1f},{wy:.1f}) rotate(-40)">'
                       f'<rect x="-4" y="-34" width="8" height="40" rx="3" fill="{PAL["charcoal"]}" stroke="{INK}" stroke-width="2"/>'
                       f'<rect x="-9" y="-46" width="18" height="14" rx="2" fill="{PAL["tan"]}" stroke="{INK}" stroke-width="2"/>'
                       f'<path d="M -8,-46 L -10,-58 L 0,-48 L 10,-58 L 8,-46" fill="{PAL["tan"]}" stroke="{INK}" stroke-width="2" stroke-linejoin="round"/></g>')
        if pr == "comb":
            wx, wy = p["wriL"]
            out.append(f'<g transform="translate({wx:.1f},{wy:.1f}) rotate(70)">'
                       f'<rect x="-26" y="-5" width="52" height="10" rx="3" fill="{PAL["tan"]}" stroke="{INK}" stroke-width="2"/>'
                       + "".join(f'<line x1="{-22+i*7}" y1="5" x2="{-22+i*7}" y2="15" stroke="{INK}" stroke-width="2"/>' for i in range(7)) + '</g>')
    out.append(extra)
    return "".join(out)

def draw_character(pose, outfit="everyday", face="neutral", props=(), ground=True, extra="", behind=""):
    """Draws character in local coordinate space (ground y=0)."""
    out = []
    if ground:
        out.append(f'<ellipse cx="0" cy="4" rx="120" ry="16" fill="#000" opacity="0.10"/>')
    if behind:
        out.append(behind)
    out.append(draw_body(pose, outfit, face, props, extra=extra))
    return "".join(out)

def place(svg, tx=0, ty=0, sc=1.0, rot=0, flip=False):
    sx = -sc if flip else sc
    return f'<g transform="translate({tx:.1f},{ty:.1f}) rotate({rot:.1f}) scale({sx:.3f},{sc:.3f})">{svg}</g>'

# ---------------------------------------------------------------- alternate views
def draw_head_back(hx, hy, hair_only=False):
    out = []
    # back hair mass, slightly fuller
    out.append(curve(
        f"M {hx-44:.1f},{hy+22:.1f} C {hx-56:.1f},{hy-30:.1f} {hx-32:.1f},{hy-62:.1f} {hx:.1f},{hy-62:.1f} "
        f"C {hx+32:.1f},{hy-62:.1f} {hx+56:.1f},{hy-30:.1f} {hx+44:.1f},{hy+22:.1f} "
        f"C {hx+47:.1f},{hy+54:.1f} {hx+36:.1f},{hy+74:.1f} {hx+23:.1f},{hy+72:.1f} "
        f"C {hx+18:.1f},{hy+56:.1f} {hx+16:.1f},{hy+40:.1f} {hx+12:.1f},{hy+34:.1f} "
        f"L {hx-12:.1f},{hy+34:.1f} C {hx-16:.1f},{hy+40:.1f} {hx-18:.1f},{hy+56:.1f} {hx-23:.1f},{hy+72:.1f} "
        f"C {hx-36:.1f},{hy+74:.1f} {hx-47:.1f},{hy+54:.1f} {hx-44:.1f},{hy+22:.1f} Z", PAL["hair"]))
    if hair_only:
        return "".join(out)
    out.append(curve(f"M {hx-30:.1f},{hy-4:.1f} C {hx-34:.1f},{hy-40:.1f} {hx-18:.1f},{hy-54:.1f} {hx:.1f},{hy-54:.1f} "
                     f"C {hx+18:.1f},{hy-54:.1f} {hx+34:.1f},{hy-40:.1f} {hx+30:.1f},{hy-4:.1f} "
                     f"C {hx+24:.1f},{hy-20:.1f} {hx+12:.1f},{hy-24:.1f} {hx:.1f},{hy-18:.1f} "
                     f"C {hx-12:.1f},{hy-24:.1f} {hx-24:.1f},{hy-20:.1f} {hx-30:.1f},{hy-4:.1f} Z", PAL["hair"]))
    out.append(f'<path d="M {hx-18:.1f},{hy-36:.1f} q 18,-10 36,-2" fill="none" stroke="{PAL["hair_hi"]}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>')
    out.append(f'<path d="M {hx-10:.1f},{hy+20:.1f} q 10,6 20,0" fill="none" stroke="{PAL["hair_hi"]}" stroke-width="3" opacity="0.5"/>')
    return "".join(out)

def draw_head_side(hx, hy, expr="neutral", facing=1, hair_only=False):
    """Profile head facing right if facing=1."""
    f = facing
    out = []
    # hair mass (back of head on left)
    out.append(curve(
        f"M {hx-2*f:.1f},{hy-52:.1f} C {hx-34*f:.1f},{hy-52:.1f} {hx-46*f:.1f},{hy-20:.1f} {hx-40*f:.1f},{hy+16:.1f} "
        f"C {hx-38*f:.1f},{hy+50:.1f} {hx-26*f:.1f},{hy+66:.1f} {hx-12*f:.1f},{hy+62:.1f} "
        f"C {hx-14*f:.1f},{hy+40:.1f} {hx-10*f:.1f},{hy+24:.1f} {hx-4*f:.1f},{hy+14:.1f} "
        f"L {hx+12*f:.1f},{hy+14:.1f} C {hx+18*f:.1f},{hy+6:.1f} {hx+24*f:.1f},{hy-8:.1f} {hx+27*f:.1f},{hy-20:.1f} "
        f"C {hx+24*f:.1f},{hy-40:.1f} {hx+14*f:.1f},{hy-52:.1f} {hx-2*f:.1f},{hy-52:.1f} Z", PAL["hair"]))
    if hair_only:
        return "".join(out)
    # face profile
    out.append(curve(
        f"M {hx+22*f:.1f},{hy-22:.1f} C {hx+30*f:.1f},{hy-8:.1f} {hx+33*f:.1f},{hy+4:.1f} {hx+31*f:.1f},{hy+12:.1f} "
        f"C {hx+30*f:.1f},{hy+16:.1f} {hx+30*f:.1f},{hy+22:.1f} {hx+27*f:.1f},{hy+26:.1f} "
        f"C {hx+26*f:.1f},{hy+32:.1f} {hx+22*f:.1f},{hy+38:.1f} {hx+14*f:.1f},{hy+42:.1f} "
        f"C {hx+2*f:.1f},{hy+46:.1f} {hx-12*f:.1f},{hy+40:.1f} {hx-18*f:.1f},{hy+28:.1f} "
        f"L {hx-18*f:.1f},{hy-10:.1f} C {hx-16*f:.1f},{hy-24:.1f} {hx+10*f:.1f},{hy-30:.1f} {hx+22*f:.1f},{hy-22:.1f} Z",
        PAL["skin"]))
    # ear
    out.append(f'<ellipse cx="{hx-6*f:.1f}" cy="{hy+8:.1f}" rx="6" ry="9" fill="{PAL["skin"]}" stroke="{INK}" stroke-width="2"/>')
    # eye
    ey = hy + 3
    out.append(f'<ellipse cx="{hx+18*f:.1f}" cy="{ey:.1f}" rx="5.6" ry="7.4" fill="{PAL["white"]}" stroke="{INK}" stroke-width="2"/>')
    out.append(f'<ellipse cx="{hx+19*f:.1f}" cy="{ey+0.5:.1f}" rx="3.6" ry="5.2" fill="#4A3A2C"/>')
    out.append(f'<circle cx="{hx+18*f:.1f}" cy="{ey-1.8:.1f}" r="1.2" fill="#fff"/>')
    out.append(f'<path d="M {hx+11*f:.1f},{ey-5:.1f} q 7,-3 14,0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    # brow
    out.append(f'<path d="M {hx+10*f:.1f},{hy-14:.1f} q 8,-3 16,1" fill="none" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>')
    # mouth
    my = hy + 27
    if expr in ("greet", "smile", "relief"):
        out.append(f'<path d="M {hx+16*f:.1f},{my} q 7,4 11,-3" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    elif expr in ("frust", "determine", "effort"):
        out.append(f'<path d="M {hx+15*f:.1f},{my+2} q 6,-3 11,0" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    else:
        out.append(f'<path d="M {hx+15*f:.1f},{my} q 6,2 11,-1" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>')
    # fringe
    out.append(curve(
        f"M {hx+28*f:.1f},{hy-24:.1f} C {hx+26*f:.1f},{hy-46:.1f} {hx+6*f:.1f},{hy-56:.1f} {hx-10*f:.1f},{hy-48:.1f} "
        f"C {hx-28*f:.1f},{hy-42:.1f} {hx-32*f:.1f},{hy-26:.1f} {hx-28*f:.1f},{hy-8:.1f} "
        f"C {hx-20*f:.1f},{hy-22:.1f} {hx-4*f:.1f},{hy-26:.1f} {hx+8*f:.1f},{hy-20:.1f} "
        f"C {hx+16*f:.1f},{hy-24:.1f} {hx+22*f:.1f},{hy-24:.1f} {hx+28*f:.1f},{hy-24:.1f} Z", PAL["hair"]))
    out.append(f'<path d="M {hx-18*f:.1f},{hy-36:.1f} q 14,-8 30,-4" fill="none" stroke="{PAL["hair_hi"]}" stroke-width="4" stroke-linecap="round" opacity="0.7"/>')
    return "".join(out)

def pose_side():
    """Compact side-profile stance (accepts x)."""
    p = base_pose()
    p["hipL"] = (-14, -340); p["hipR"] = (14, -340)
    p["kneeL"] = (-15, -190); p["kneeR"] = (15, -190)
    p["ankL"] = (-16, -45); p["ankR"] = (16, -45)
    p["footL"] = (-4, -6); p["footR"] = (36, -6)
    p["shdL"] = (-22, -545); p["shdR"] = (20, -545)
    p["elbL"] = (-24, -415); p["elbR"] = (26, -415)
    p["wriL"] = (-22, -292); p["wriR"] = (28, -292)
    return p

def pose_side_back():
    p = pose_side()
    return p

def draw_character_generic(pose, outfit="everyday", face="neutral", view="front", props=(), ground=True):
    """view: front | threeq | side | threeq_rear | back"""
    if view == "front":
        return draw_character(pose, outfit, face, props, ground)
    if view == "threeq":
        # head turned; body slightly rotated feel via asymmetric shoulders
        p = dict(pose)
        hx, hy = p["head"]
        body = draw_body(p, outfit, face, props, show_hair=False)
        head = draw_head(hx, hy, face, view="threeq")
        g = f'<ellipse cx="0" cy="4" rx="120" ry="16" fill="#000" opacity="0.10"/>' if ground else ""
        return g + body + head
    if view == "side":
        p = pose_side()
        o = OUTFITS[outfit]
        out = []
        if ground:
            out.append(f'<ellipse cx="0" cy="4" rx="90" ry="14" fill="#000" opacity="0.10"/>')
        # back hair first
        out.append(draw_head_side(10, -625, face, facing=1, hair_only=True))
        skin = PAL["skin"]
        # legs (near leg slightly offset)
        for i, side in enumerate(("L", "R")):
            off = 0 if side == "L" else 10
            hip = (p["hip" + side][0], p["hip" + side][1]); knee = (p["knee" + side][0] + off, -190); ank = (p["ank" + side][0] + off, -45); toe = (p["foot" + side][0] + off, -6)
            out.append(limb([hip, knee, ank], 36 if not o["shorts"] else 32, skin if o["shorts"] else PAL[o["pants"]]))
            if o["shorts"]:
                mid = (hip[0], hip[1] + 78)
                out.append(limb([hip, mid], 42, PAL[o["pants"]]))
            out.append(_shoe(ank, toe, PAL[o["shoes"]], PAL[o["shoe_sole"]]))
        # torso side: narrow
        out.append(curve(f"M -30,-556 C -6,-566 22,-562 32,-548 C 38,-520 36,-470 30,-430 "
                         f"C 30,-386 28,-360 30,-334 L -26,-326 C -32,-360 -34,-420 -32,-470 C -34,-510 -34,-540 -30,-556 Z",
                         PAL[o["layer"]] if o["layer"] else PAL[o["top"]]))
        if o["layer"]:
            out.append(curve(f"M 10,-552 L 26,-552 L 20,-500 Z", PAL[o["top"]], stroke=INK, sw=2))
        if o["apron"]:
            out.append(curve(f"M -26,-534 L 28,-534 L 34,-262 L -20,-262 Z", PAL["cream"], stroke=INK, sw=2.2))
        # arm (near arm only)
        if o["sleeves"] == "long":
            out.append(limb([(6, -545), (14, -415), (18, -292)], 30, PAL[o["layer"]] if o["layer"] else PAL[o["top"]]))
        elif o["sleeves"] == "rolled":
            out.append(limb([(6, -545), (14, -432)], 30, PAL[o["layer"]] if o["layer"] else PAL[o["top"]]))
            out.append(limb([(14, -432), (18, -292)], 24, skin))
        else:
            out.append(limb([(6, -545), (14, -450)], 28, PAL[o["top"]]))
            out.append(limb([(14, -450), (18, -292)], 24, skin))
        out.append(hand(18, -292, 11, skin))
        if o["watch"]:
            out.append(f'<rect x="6" y="-318" width="22" height="9" rx="4" fill="{PAL["charcoal"]}" stroke="{INK}" stroke-width="2"/>')
            out.append(f'<rect x="11" y="-326" width="13" height="9" rx="3" fill="{PAL["charcoal_sh"]}" stroke="{INK}" stroke-width="2"/>')
        # neck
        out.append(rrect(-11, -592, 22, 30, 6, PAL["skin_sh"], stroke=INK, sw=2))
        out.append(draw_head_side(10, -625, face, facing=1))
        return "".join(out)
    if view in ("back", "threeq_rear"):
        p = dict(pose)
        hx, hy = p["head"]
        body = draw_body(p, outfit, face, props, show_hair=False)
        # neck
        neck = rrect(hx - 11, hy + 34, 22, 30, 6, PAL["skin_sh"], stroke=INK, sw=2)
        if view == "threeq_rear":
            hx2 = hx + 10
            out_extra = f'<ellipse cx="{hx2+30:.1f}" cy="{hy+8:.1f}" rx="5" ry="8" fill="{PAL["skin"]}" stroke="{INK}" stroke-width="2"/>'
            head = draw_head_back(hx2, hy) + out_extra
        else:
            head = draw_head_back(hx, hy)
        g = f'<ellipse cx="0" cy="4" rx="120" ry="16" fill="#000" opacity="0.10"/>' if ground else ""
        return g + body + neck + head
    return draw_character(pose, outfit, face, props, ground)
