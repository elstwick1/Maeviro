#!/usr/bin/env python3
"""MAEVIRO - phone UI screens (vector, typeset). Fictional sample data only."""
from maeviro_lib import PAL, INK

F = "DejaVu Sans"


def _tabs(x, y, w, h, active):
    s = []
    tabs = ["Today", "Craft", "Run", "Build", "Me"]
    s.append(f'<line x1="{x+8}" y1="{y+h-46}" x2="{x+w-8}" y2="{y+h-46}" stroke="{PAL["charcoal"]}" stroke-width="2" opacity="0.22"/>')
    for i, t in enumerate(tabs):
        tx = x + 40 + i * (w - 80) / 4
        on = (i == active)
        s.append(f'<circle cx="{tx}" cy="{y+h-28}" r="8" fill="{PAL["green"] if on else PAL["charcoal"]}" opacity="{1 if on else 0.25}"/>')
        s.append(f'<text x="{tx}" y="{y+h-10}" font-family="{F}" font-size="11" fill="{PAL["charcoal"]}" text-anchor="middle" opacity="{1 if on else 0.5}">{t}</text>')
    return "".join(s)


def ui_today(x, y, w, h):
    s = [f'<text x="{x+22}" y="{y+52}" font-family="{F}" font-size="30" font-weight="bold" fill="{PAL["charcoal"]}">Today</text>',
         f'<text x="{x+w-22}" y="{y+52}" font-family="{F}" font-size="16" fill="{PAL["charcoal"]}" text-anchor="end" opacity="0.55">Sel, 23 Des</text>',
         f'<line x1="{x+20}" y1="{y+70}" x2="{x+w-20}" y2="{y+70}" stroke="{PAL["charcoal"]}" stroke-width="2" opacity="0.18"/>']
    rows = [("07:10", "Run — 5 km easy", PAL["orange"]),
            ("09:00", "Work — 3 bookings", PAL["green"]),
            ("15:30", "Build — fix login bug", PAL["tan"]),
            ("20:30", "Wind down", PAL["charcoal"])]
    yy = y + 96
    for t, label, c in rows:
        s.append(f'<rect x="{x+20}" y="{yy}" width="8" height="74" rx="4" fill="{c}"/>')
        s.append(f'<text x="{x+42}" y="{yy+26}" font-family="{F}" font-size="17" fill="{PAL["charcoal"]}" opacity="0.6">{t}</text>')
        s.append(f'<text x="{x+42}" y="{yy+56}" font-family="{F}" font-size="21" fill="{PAL["charcoal"]}">{label}</text>')
        yy += 96
    s.append(_tabs(x, y, w, h, 0))
    return "".join(s)


def ui_build(x, y, w, h):
    s = [f'<text x="{x+22}" y="{y+52}" font-family="{F}" font-size="30" font-weight="bold" fill="{PAL["charcoal"]}">Build</text>']
    s.append(f'<rect x="{x+20}" y="{y+80}" width="{w-40}" height="190" rx="16" fill="{PAL["cream_sh"]}"/>')
    s.append(f'<text x="{x+40}" y="{y+114}" font-family="{F}" font-size="14" fill="{PAL["charcoal"]}" opacity="0.55">CURRENT TASK</text>')
    s.append(f'<text x="{x+40}" y="{y+152}" font-family="{F}" font-size="23" font-weight="bold" fill="{PAL["charcoal"]}">Login flow fails</text>')
    s.append(f'<text x="{x+40}" y="{y+182}" font-family="{F}" font-size="23" font-weight="bold" fill="{PAL["charcoal"]}">on screen wake</text>')
    s.append(f'<circle cx="{x+48}" cy="{y+232}" r="8" fill="{PAL["orange"]}"/>')
    s.append(f'<text x="{x+66}" y="{y+239}" font-family="{F}" font-size="17" fill="{PAL["orange"]}">needs reproduction</text>')
    s.append(f'<rect x="{x+20}" y="{y+292}" width="{w-40}" height="150" rx="16" fill="#ffffff" stroke="{PAL["charcoal"]}" stroke-width="2" stroke-opacity="0.22"/>')
    s.append(f'<text x="{x+40}" y="{y+326}" font-family="{F}" font-size="14" fill="{PAL["charcoal"]}" opacity="0.55">NEXT STEP</text>')
    s.append(f'<text x="{x+40}" y="{y+364}" font-family="{F}" font-size="21" fill="{PAL["charcoal"]}">Write down the repro</text>')
    s.append(f'<text x="{x+40}" y="{y+398}" font-family="{F}" font-size="21" fill="{PAL["charcoal"]}">steps — then rest.</text>')
    s.append(_tabs(x, y, w, h, 3))
    return "".join(s)


def ui_bug(x, y, w, h):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="96" fill="{PAL["charcoal"]}"/>',
         f'<text x="{x+22}" y="{y+56}" font-family="{F}" font-size="21" fill="#F1EEE6">Build · Login flow</text>',
         f'<text x="{x+22}" y="{y+140}" font-family="{F}" font-size="17" fill="{PAL["charcoal"]}" opacity="0.6">step 3 of 4 — reproduce</text>',
         f'<rect x="{x+20}" y="{y+164}" width="{w-40}" height="210" rx="16" fill="#ffffff" stroke="{INK}" stroke-width="2.4"/>',
         f'<circle cx="{x+66}" cy="{y+216}" r="21" fill="{PAL["orange"]}"/>',
         f'<text x="{x+66}" y="{y+226}" font-family="{F}" font-size="25" font-weight="bold" fill="#ffffff" text-anchor="middle">!</text>',
         f'<text x="{x+100}" y="{y+208}" font-family="{F}" font-size="22" font-weight="bold" fill="{PAL["charcoal"]}">Screen wake error</text>',
         f'<text x="{x+100}" y="{y+240}" font-family="{F}" font-size="17" fill="{PAL["charcoal"]}" opacity="0.65">state lost after resume</text>',
         f'<text x="{x+100}" y="{y+272}" font-family="{F}" font-size="17" fill="{PAL["charcoal"]}" opacity="0.65">E-0412 · sample data</text>',
         f'<rect x="{x+20}" y="{y+408}" width="{w-40}" height="72" rx="14" fill="{PAL["charcoal_sh"]}"/>',
         f'<text x="{x+w/2}" y="{y+454}" font-family="{F}" font-size="20" fill="#ffffff" text-anchor="middle">Reproduce again</text>',
         f'<rect x="{x+20}" y="{y+496}" width="{w-40}" height="72" rx="14" fill="#ffffff" stroke="{PAL["charcoal"]}" stroke-width="2.4"/>',
         f'<text x="{x+w/2}" y="{y+542}" font-family="{F}" font-size="20" fill="{PAL["charcoal"]}" text-anchor="middle">Save next step</text>']
    return "".join(s)


def ui_nextstep(x, y, w, h):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="96" fill="{PAL["charcoal"]}"/>',
         f'<text x="{x+22}" y="{y+56}" font-family="{F}" font-size="21" fill="#F1EEE6">Build · Login flow</text>',
         f'<text x="{x+22}" y="{y+140}" font-family="{F}" font-size="17" fill="{PAL["charcoal"]}" opacity="0.6">NEXT STEP — saved</text>',
         f'<rect x="{x+20}" y="{y+164}" width="{w-40}" height="176" rx="16" fill="#ffffff" stroke="{PAL["charcoal"]}" stroke-width="2.4"/>',
         f'<text x="{x+42}" y="{y+210}" font-family="{F}" font-size="20" font-weight="bold" fill="{PAL["charcoal"]}">1 · Reproduce with</text>',
         f'<text x="{x+42}" y="{y+240}" font-family="{F}" font-size="20" font-weight="bold" fill="{PAL["charcoal"]}">   screen wake on</text>',
         f'<text x="{x+42}" y="{y+276}" font-family="{F}" font-size="20" font-weight="bold" fill="{PAL["charcoal"]}">2 · Log the state</text>',
         f'<text x="{x+42}" y="{y+312}" font-family="{F}" font-size="17" fill="{PAL["charcoal"]}" opacity="0.7">tonight: rest first.</text>',
         f'<rect x="{x+20}" y="{y+372}" width="{w-40}" height="72" rx="14" fill="{PAL["green"]}"/>',
         f'<text x="{x+w/2}" y="{y+418}" font-family="{F}" font-size="20" fill="#ffffff" text-anchor="middle">Saved · close app</text>',
         f'<text x="{x+24}" y="{y+h-58}" font-family="{F}" font-size="15" fill="{PAL["charcoal"]}" opacity="0.5">task remains open</text>']
    return "".join(s)


def ui_dim(x, y, w, h):
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#30343A" opacity="0.72"/>',
         f'<text x="{x+w/2}" y="{y+h/2}" font-family="{F}" font-size="26" font-weight="bold" fill="#E8DDC7" text-anchor="middle">Screen off</text>',
         f'<text x="{x+w/2}" y="{y+h/2+40}" font-family="{F}" font-size="17" fill="#E8DDC7" text-anchor="middle" opacity="0.7">placed down</text>']
    return "".join(s)


def ui_bug_compact(x, y, w, h):
    """Compact bug screen sized to fit a 470px-tall panel insert."""
    s = [f'<rect x="{x}" y="{y}" width="{w}" height="72" fill="{PAL["charcoal"]}"/>',
         f'<text x="{x+20}" y="{y+46}" font-family="{F}" font-size="19" fill="#F1EEE6">Build · Login flow</text>',
         f'<text x="{x+20}" y="{y+104}" font-family="{F}" font-size="15" fill="{PAL["charcoal"]}" opacity="0.6">step 3 of 4 — reproduce</text>',
         f'<rect x="{x+18}" y="{y+122}" width="{w-36}" height="150" rx="14" fill="#ffffff" stroke="{INK}" stroke-width="2.4"/>',
         f'<circle cx="{x+58}" cy="{y+164}" r="17" fill="{PAL["orange"]}"/>',
         f'<text x="{x+58}" y="{y+172}" font-family="{F}" font-size="21" font-weight="bold" fill="#ffffff" text-anchor="middle">!</text>',
         f'<text x="{x+86}" y="{y+158}" font-family="{F}" font-size="19" font-weight="bold" fill="{PAL["charcoal"]}">Screen wake error</text>',
         f'<text x="{x+86}" y="{y+186}" font-family="{F}" font-size="15" fill="{PAL["charcoal"]}" opacity="0.65">state lost after resume</text>',
         f'<text x="{x+86}" y="{y+212}" font-family="{F}" font-size="15" fill="{PAL["charcoal"]}" opacity="0.65">E-0412 · sample data</text>',
         f'<rect x="{x+18}" y="{y+292}" width="{w-36}" height="62" rx="12" fill="{PAL["charcoal_sh"]}"/>',
         f'<text x="{x+w/2}" y="{y+332}" font-family="{F}" font-size="18" fill="#ffffff" text-anchor="middle">Reproduce again</text>',
         f'<rect x="{x+18}" y="{y+366}" width="{w-36}" height="62" rx="12" fill="#ffffff" stroke="{PAL["charcoal"]}" stroke-width="2.4"/>',
         f'<text x="{x+w/2}" y="{y+406}" font-family="{F}" font-size="18" fill="{PAL["charcoal"]}" text-anchor="middle">Save next step</text>']
    return "".join(s)
