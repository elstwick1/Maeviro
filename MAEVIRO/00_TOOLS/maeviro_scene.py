#!/usr/bin/env python3
"""MAEVIRO - scene primitives for storyboard panels (vector, zero-credit)."""
import math
from maeviro_lib import PAL, INK, text, place, rrect, curve, limb, poly, draw_character, draw_character_generic, draw_head, draw_head_back, draw_head_side, hand

W, H = 1600, 900


def sky(c_top="#CFE0E8", c_bot="#E8EFEA", h=560):
    return (f'<defs><linearGradient id="skyg" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{c_top}"/><stop offset="1" stop-color="{c_bot}"/></linearGradient></defs>'
            f'<rect x="0" y="0" width="{W}" height="{h}" fill="url(#skyg)"/>')


def sun(x, y, r=70, col="#FFF3D0"):
    return f'<circle cx="{x}" cy="{y}" r="{r*1.9}" fill="{col}" opacity="0.25"/><circle cx="{x}" cy="{y}" r="{r}" fill="{col}" opacity="0.9"/>'


def cloud(x, y, s=1.0, col="#FFFFFF", op=0.85):
    return (f'<g transform="translate({x},{y}) scale({s})" opacity="{op}">'
            f'<ellipse cx="0" cy="0" rx="60" ry="24" fill="{col}"/><ellipse cx="45" cy="8" rx="50" ry="20" fill="{col}"/>'
            f'<ellipse cx="-45" cy="10" rx="44" ry="18" fill="{col}"/></g>')


def tree(x, y, s=1.0, leaf="#5C7A5A", trunk="#6B5140"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-10" y="-120" width="20" height="120" fill="{trunk}"/>'
            f'<circle cx="0" cy="-180" r="86" fill="{leaf}"/><circle cx="-60" cy="-140" r="58" fill="{leaf}"/>'
            f'<circle cx="62" cy="-146" r="56" fill="{leaf}"/>'
            f'<circle cx="-20" cy="-210" r="48" fill="#6E8D69" opacity="0.7"/></g>')


def bush(x, y, s=1.0, leaf="#5C7A5A"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="-40" cy="0" rx="46" ry="30" fill="{leaf}"/><ellipse cx="30" cy="4" rx="50" ry="32" fill="{leaf}"/>'
            f'<ellipse cx="0" cy="-18" rx="44" ry="32" fill="#6E8D69"/></g>')


def city(x, y, s=1.0, col="#BFCBD2", col2="#A9B8C1", n=7):
    out = [f'<g transform="translate({x},{y}) scale({s})">']
    hs = [120, 190, 150, 240, 170, 130, 210][:n]
    cx = 0
    for i, h in enumerate(hs):
        out.append(f'<rect x="{cx}" y="{-h}" width="86" height="{h}" fill="{col if i%2 else col2}"/>')
        for wx in range(12, 76, 24):
            for wy in range(-h + 14, -20, 30):
                out.append(f'<rect x="{cx+wx}" y="{wy}" width="12" height="16" fill="#E8EEF0" opacity="0.55"/>')
        cx += 96
    out.append('</g>')
    return "".join(out)


def road_path(y_top=600, y_bot=900, c="#C9BFA9", edge="#B3A78E"):
    return (f'<rect x="0" y="{y_top}" width="{W}" height="{y_bot-y_top}" fill="{c}"/>'
            f'<path d="M 0,{y_top} L {W},{y_top}" stroke="{edge}" stroke-width="4"/>'
            f'<path d="M {W*0.25},{y_top+20} L {W*0.05},{y_bot}" stroke="#E3DCCB" stroke-width="6" opacity="0.7"/>'
            f'<path d="M {W*0.55},{y_top+18} L {W*0.62},{y_bot}" stroke="#E3DCCB" stroke-width="14" opacity="0.55"/>')


def fence(y, x0=0, x1=W, h=70, col="#9C8F77"):
    out = [f'<rect x="{x0}" y="{y-h+22}" width="{x1-x0}" height="8" fill="{col}"/>',
           f'<rect x="{x0}" y="{y-h+44}" width="{x1-x0}" height="8" fill="{col}"/>']
    for x in range(x0, x1, 70):
        out.append(f'<rect x="{x}" y="{y-h}" width="10" height="{h}" fill="{col}"/>')
    return "".join(out)


# ---------------------------------------------------------------- interiors

def room_wall(c="#EFE6D6", floor_c="#D8C9AE", floor_y=640):
    return (f'<rect x="0" y="0" width="{W}" height="{floor_y}" fill="{c}"/>'
            f'<rect x="0" y="{floor_y}" width="{W}" height="{H-floor_y}" fill="{floor_c}"/>'
            f'<path d="M 0,{floor_y} L {W},{floor_y}" stroke="#B9A98B" stroke-width="4"/>')


def window(x, y, w, h, light="#FBF1DA", frame="#C9B79A", sx=None, sy=None):
    """Window with optional slanted light beam."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{light}" stroke="{frame}" stroke-width="12"/>',
           f'<line x1="{x+w/2}" y1="{y}" x2="{x+w/2}" y2="{y+h}" stroke="{frame}" stroke-width="8"/>',
           f'<line x1="{x}" y1="{y+h*0.45}" x2="{x+w}" y2="{y+h*0.45}" stroke="{frame}" stroke-width="8"/>']
    return "".join(out)


def light_beam(x, y, w, h, col="#FFF3CF", op=0.30):
    return f'<polygon points="{x},{y} {x+w},{y} {x+w+h*0.8},{y+h} {x-h*0.2},{y+h}" fill="{col}" opacity="{op}"/>'


def floor_shadow(cx, cy, rx=150, ry=22, op=0.16):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000" opacity="{op}"/>'


def barbershop_bg():
    out = []
    # wall
    out.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#E7D9C2"/>')
    # wainscot
    out.append(f'<rect x="0" y="520" width="{W}" height="120" fill="#C8B394"/>')
    out.append(f'<line x1="0" y1="520" x2="{W}" y2="520" stroke="#A98F6C" stroke-width="3"/>')
    # floor
    out.append(f'<rect x="0" y="640" width="{W}" height="260" fill="#9C8871"/>')
    out.append(f'<path d="M 0,640 L {W},640" stroke="#7E6B55" stroke-width="4"/>')
    # mirror
    out.append(f'<rect x="90" y="140" width="330" height="390" rx="14" fill="#CFE0DA" stroke="#8B6F4E" stroke-width="16"/>')
    out.append(f'<path d="M 130,470 L 380,180" stroke="#FFFFFF" stroke-width="14" opacity="0.25"/>')
    # shelf w/ bottles
    out.append(f'<rect x="90" y="560" width="330" height="14" fill="#8B6F4E"/>')
    for i, c in enumerate(["#23463B", "#C66A43", "#E8DDC7", "#30343A", "#B68B63"]):
        out.append(f'<rect x="{110+i*60}" y="{520}" width="30" height="42" rx="6" fill="{c}"/>')
    # pendant lamps
    for lx in (520, 1180):
        out.append(f'<line x1="{lx}" y1="0" x2="{lx}" y2="120" stroke="#3A332C" stroke-width="4"/>')
        out.append(f'<path d="M {lx-60},170 Q {lx},90 {lx+60},170 Z" fill="#3F5A4D" stroke="{INK}" stroke-width="3"/>')
        out.append(f'<ellipse cx="{lx}" cy="172" rx="50" ry="12" fill="#FFE3A8"/>')
        out.append(f'<ellipse cx="{lx}" cy="260" rx="150" ry="110" fill="#FFE3A8" opacity="0.13"/>')
    # barber chair (customer) left-center
    out.append(f'<g transform="translate(520,640)">'
               f'<rect x="-60" y="-20" width="120" height="120" fill="#2F3A36"/>'
               f'<rect x="-100" y="-60" width="200" height="60" rx="16" fill="#3C5147" stroke="{INK}" stroke-width="3"/>'
               f'<rect x="-110" y="-360" width="40" height="310" rx="16" fill="#3C5147" stroke="{INK}" stroke-width="3"/>'
               f'<rect x="-60" y="-60" width="120" height="30" rx="12" fill="#56705F" stroke="{INK}" stroke-width="3"/></g>')
    # work counter right
    out.append(f'<rect x="900" y="600" width="620" height="30" rx="6" fill="#B68B63" stroke="{INK}" stroke-width="3"/>')
    out.append(f'<rect x="930" y="630" width="560" height="270" fill="#8A6B4B"/>')
    return "".join(out)


def customer_back(x, y, s=1.0, cape="#E8DDC7", hair="#3B3330"):
    """Generic non-identifiable client seen from behind, seated."""
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<path d="M -86,0 Q -98,-120 -70,-196 Q 0,-236 70,-196 Q 98,-120 86,0 Z" fill="{cape}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M -58,-196 Q -62,-268 0,-276 Q 62,-268 58,-196 Q 40,-214 0,-216 Q -40,-214 -58,-196 Z" fill="{cape}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-304" rx="48" ry="54" fill="{hair}" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-292" rx="34" ry="40" fill="#332C29"/>'
            f'<path d="M -52,-318 Q -64,-380 0,-386 Q 64,-380 52,-318 Q 40,-352 0,-352 Q -40,-352 -52,-318 Z" fill="{hair}" stroke="{INK}" stroke-width="3"/></g>')


def desk_setup(x, y, s=1.0, lamp=True, laptop=True, phone=False, night=True):
    """Simple desk with lamp, laptop, maybe phone. Origin = desk top center."""
    wood = "#8A6B4B" if night else "#B68B63"
    wood_d = "#6E553B" if night else "#9C7450"
    out = [f'<g transform="translate({x},{y}) scale({s})">']
    out.append(f'<rect x="-420" y="0" width="840" height="26" rx="6" fill="{wood}" stroke="{INK}" stroke-width="3"/>')
    out.append(f'<rect x="-400" y="26" width="800" height="300" fill="{wood_d}"/>')
    out.append(f'<rect x="-360" y="60" width="240" height="180" rx="6" fill="none" stroke="#4E3C2A" stroke-width="4"/>')
    out.append(f'<rect x="-360" y="60" width="240" height="180" rx="6" fill="#000" opacity="0.12"/>')
    if lamp:
        out.append(f'<ellipse cx="300" cy="2" rx="60" ry="12" fill="#3A332C"/>')
        out.append(f'<path d="M 300,0 L 300,-180 L 360,-210" fill="none" stroke="#3A332C" stroke-width="10" stroke-linecap="round"/>')
        out.append(f'<path d="M 330,-250 L 430,-214 L 396,-160 L 310,-190 Z" fill="#C66A43" stroke="{INK}" stroke-width="3"/>')
        out.append(f'<polygon points="340,-206 430,-196 520,120 240,120" fill="#FFE3A8" opacity="0.30"/>')
        out.append(f'<ellipse cx="300" cy="2" rx="220" ry="70" fill="#FFE3A8" opacity="0.14"/>')
    if laptop:
        out.append(f'<g transform="translate(-160,0)">'
                   f'<path d="M -150,0 L 150,0 L 130,-14 L -130,-14 Z" fill="#3B4046" stroke="{INK}" stroke-width="3"/>'
                   f'<path d="M -120,-14 L 110,-14 L 96,-190 L -106,-190 Z" fill="#2F353B" stroke="{INK}" stroke-width="3"/>'
                   f'<path d="M -100,-30 L 92,-30 L 82,-174 L -90,-174 Z" fill="#DCEAE2"/>'
                   f'<rect x="-78" y="-150" width="90" height="8" rx="4" fill="#23463B" opacity="0.8"/>'
                   f'<rect x="-78" y="-132" width="130" height="6" rx="3" fill="#30343A" opacity="0.35"/>'
                   f'<rect x="-78" y="-118" width="110" height="6" rx="3" fill="#30343A" opacity="0.35"/>'
                   f'<rect x="-78" y="-104" width="120" height="6" rx="3" fill="#30343A" opacity="0.25"/></g>')
    if phone:
        out.append(f'<g transform="translate(150,0)"><rect x="-28" y="-56" width="56" height="56" rx="10" fill="#30343A" stroke="{INK}" stroke-width="3"/>'
                   f'<rect x="-21" y="-49" width="42" height="42" rx="5" fill="#DCEAE2"/></g>')
    out.append('</g>')
    return "".join(out)


def door_closed(x, y, w=210, h=440, col="#C9B79A", col2="#B3A086"):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{col}" stroke="{INK}" stroke-width="4"/>'
            f'<rect x="{x+18}" y="{y+22}" width="{w-36}" height="{h-140}" rx="4" fill="{col2}"/>'
            f'<rect x="{x+18}" y="{y+h-100}" width="{w-36}" height="80" rx="4" fill="{col2}"/>'
            f'<circle cx="{x+w-34}" cy="{y+h*0.55}" r="9" fill="#8A6B4B" stroke="{INK}" stroke-width="3"/>')


def shoe_pair(x, y, s=1.0, col="#C66A43", sole="#E8DDC7", rot=0):
    def one(cx):
        return (f'<g transform="translate({cx},0)">'
                f'<path d="M -70,0 Q -66,-46 -22,-48 Q 12,-46 40,-26 Q 74,-14 82,0 Z" fill="{col}" stroke="{INK}" stroke-width="3"/>'
                f'<path d="M -70,0 L 82,0 L 78,14 L -66,14 Z" fill="{sole}" stroke="{INK}" stroke-width="3"/>'
                f'<path d="M -20,-44 L 20,-34 M -18,-32 L 24,-22" stroke="{INK}" stroke-width="2.5" opacity="0.6"/></g>')
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})">{one(-95)}{one(95)}</g>'


def folded_shirt(x, y, s=1.0, col="#23463B", tee="#E8DDC7"):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<rect x="-110" y="-150" width="220" height="40" rx="8" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="-110" y="-108" width="220" height="100" rx="8" fill="{col}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M -40,-150 L 0,-138 L 40,-150 L 40,-120 L 0,-108 L -40,-120 Z" fill="{tee}" stroke="{INK}" stroke-width="3"/>'
            f'<line x1="-110" y1="-108" x2="110" y2="-108" stroke="{INK}" stroke-width="2" opacity="0.4"/></g>')


def charging_puck(x, y, s=1.0):
    return (f'<g transform="translate({x},{y}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="70" ry="18" fill="#30343A" stroke="{INK}" stroke-width="3"/>'
            f'<ellipse cx="0" cy="-6" rx="54" ry="13" fill="#3F454C" stroke="{INK}" stroke-width="2"/>'
            f'<rect x="-16" y="-70" width="32" height="64" rx="8" fill="#30343A" stroke="{INK}" stroke-width="3"/>'
            f'<rect x="-10" y="-62" width="20" height="44" rx="3" fill="#DCEAE2"/>'
            f'<path d="M -6,-46 L 4,-46 L -2,-36 L 8,-36" stroke="#C66A43" stroke-width="3" fill="none"/>'
            f'<path d="M 34,-40 Q 64,-30 70,0" stroke="#30343A" stroke-width="4" fill="none"/>'
            f'<circle cx="70" cy="-2" r="5" fill="#C66A43"/></g>')


def phone_ui_small(x, y, s=1.0, kind="today", rot=0):
    """Reusable phone UI for panels (vector, typeset)."""
    from maeviro_scene_ui import ui_today, ui_build, ui_bug, ui_nextstep, ui_dim
    fn = {"today": ui_today, "build": ui_build, "bug": ui_bug, "nextstep": ui_nextstep, "dim": ui_dim}[kind]
    w, h = 360, 720
    s_ = [f'<g transform="translate({x},{y}) rotate({rot}) scale({s}) translate({-w/2},{-h/2})">']
    s_.append(f'<rect x="0" y="0" width="{w}" height="{h}" rx="34" fill="#30343A" stroke="{INK}" stroke-width="4"/>')
    s_.append(f'<rect x="12" y="18" width="{w-24}" height="{h-36}" rx="24" fill="#F7F4EC"/>')
    s_.append(f'<rect x="{w/2-32}" y="8" width="64" height="9" rx="4" fill="#24272C"/>')
    s_.append(fn(12, 18, w - 24, h - 36))
    s_.append('</g>')
    return "".join(s_)


def person_simple(x, y, s=1.0, top="#B68B63", pants="#30343A", skin="#D9A782", hair="#3B3330", face="neutral"):
    """Generic supporting-character silhouette (PROPOSAL, non-identifiable)."""
    out = [f'<g transform="translate({x},{y}) scale({s})">']
    out.append(limb([(-18, -300), (-24, -160), (-24, -40)], 34, pants))
    out.append(limb([(18, -300), (24, -160), (24, -40)], 34, pants))
    out.append(f'<ellipse cx="-28" cy="-10" rx="34" ry="14" fill="#30343A" stroke="{INK}" stroke-width="4"/>')
    out.append(f'<ellipse cx="30" cy="-10" rx="34" ry="14" fill="#30343A" stroke="{INK}" stroke-width="4"/>')
    out.append(curve("M -52,-470 C -52,-490 -30,-492 -18,-492 L 18,-492 C 30,-492 52,-490 52,-470 "
                     "C 58,-400 44,-330 40,-296 L -40,-296 C -44,-330 -58,-400 -52,-470 Z", top))
    out.append(limb([(-50, -470), (-62, -380), (-56, -290)], 28, top))
    out.append(limb([(50, -470), (62, -380), (56, -290)], 28, top))
    out.append(hand(-56, -288, 12, skin))
    out.append(hand(56, -288, 12, skin))
    out.append(rrect(-11, -520, 22, 30, 6, "#C28F6C", stroke=INK, sw=3))
    out.append(f'<ellipse cx="0" cy="-560" rx="34" ry="38" fill="{hair}" stroke="{INK}" stroke-width="4"/>')
    out.append(f'<ellipse cx="0" cy="-548" rx="27" ry="30" fill="{skin}"/>')
    out.append(f'<path d="M -34,-566 Q -36,-604 0,-606 Q 36,-604 34,-566 Q 24,-588 0,-584 Q -24,-588 -34,-566 Z" fill="{hair}"/>')
    out.append(f'<circle cx="-10" cy="-548" r="3" fill="{INK}"/><circle cx="10" cy="-548" r="3" fill="{INK}"/>')
    out.append(f'<path d="M -7,-530 q 7,4 14,0" stroke="{INK}" stroke-width="2.5" fill="none"/>')
    out.append('</g>')
    return "".join(out)


def motion_lines(x, y, n=3, w=120, gap=22, col="#FFFFFF"):
    out = []
    for i in range(n):
        out.append(f'<line x1="{x}" y1="{y+i*gap}" x2="{x-w}" y2="{y+i*gap}" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity="0.55"/>')
    return "".join(out)


def caption_box(textline, x=60, y=810, size=20):
    return (f'<rect x="{x-20}" y="{y-30}" width="{len(textline)*size*0.62+40}" height="{size+22}" rx="8" fill="#000" opacity="0.45"/>'
            + text(x, y, textline, size, "#FFFFFF", "bold"))
