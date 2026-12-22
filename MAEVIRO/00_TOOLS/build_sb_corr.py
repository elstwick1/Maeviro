import sys; sys.path.insert(0,'.')
import maeviro_lib as L
import maeviro_scene as S
from render_util import to_png

P = L.PAL; INK = L.INK
W, H = S.W, S.H
OUT = "../07_CORRECTIONS/"
B = {}

# ---------- helpers
def label(title, sub, dur):
    return (f'<rect x="0" y="{H-64}" width="{W}" height="64" fill="#1E2228" opacity="0.92"/>'
            + L.text(24, H-24, title, 24, "#F3EEE2", "bold")
            + L.text(W-24, H-24, dur, 22, "#F3EEE2", "bold", "end"))

# ================================================== P01  A day begins (0:00-0:35)
b = []
b.append('<rect x="0" y="0" width="1600" height="900" fill="#E9DFCE"/>')
# window light
b.append(S.window(1050, 90, 400, 330, "#FBEFD7"))
b.append(S.light_beam(1050, 150, 400, 560, "#FFF3CF", 0.28))
# bed (right) with sleeping figure hint
b.append('<rect x="700" y="500" width="620" height="230" rx="18" fill="#D9CBB0" stroke="#2B2A2E" stroke-width="4"/>')
b.append('<rect x="700" y="470" width="620" height="70" rx="18" fill="#E8DDC7" stroke="#2B2A2E" stroke-width="4"/>')
b.append('<path d="M 760,470 Q 800,330 960,330 Q 1090,340 1140,470 Z" fill="#23463B" stroke="#2B2A2E" stroke-width="4"/>')  # duvet lump
b.append('<ellipse cx="1160" cy="430" rx="80" ry="60" fill="#E8DDC7" stroke="#2B2A2E" stroke-width="4"/>')  # pillow
b.append('<path d="M 1120,400 Q 1180,360 1240,410" fill="none" stroke="#C9B79A" stroke-width="6"/>')
# bedside table + phone (foreground, large)
b.append('<rect x="150" y="560" width="360" height="300" rx="14" fill="#B68B63" stroke="#2B2A2E" stroke-width="4"/>')
b.append('<rect x="170" y="600" width="320" height="90" rx="10" fill="#9C7450" stroke="#2B2A2E" stroke-width="3"/>')
b.append('<rect x="150" y="540" width="360" height="26" rx="8" fill="#C49A6E" stroke="#2B2A2E" stroke-width="4"/>')
# phone in foreground showing Today
b.append(S.phone_ui_small(330, 330, 0.52, "today", rot=-6))
b.append('<ellipse cx="330" cy="560" rx="150" ry="22" fill="#000" opacity="0.18"/>')
# small clock read
b.append(L.text(60, 70, "07:04", 58, "#30343A", "bold"))
b.append(L.text(64, 112, "LAYAN — pagi", 20, "#30343A", "normal", opacity=0.65))
b.append(label("P01 · A DAY BEGINS — insert phone beside bed → medium (wake)", "0:00–0:35", "0:35"))
B["P01"] = (b, "fade")

# ================================================== P02  Lace up (0:35-1:05)
b = []
b.append(S.sky("#D9E8EE", "#EFF2E8", 600))
b.append(S.sun(1300, 180, 70))
b.append(S.cloud(1150, 150, 1.0))
b.append(S.cloud(400, 120, 0.8))
b.append(S.city(0, 620, 0.8))
b.append(S.road_path(640, 900, "#C9BFA9"))
b.append(S.fence(640, 0, W, 70))
b.append(S.tree(1450, 640, 1.1))
b.append(S.bush(200, 660, 0.9))
# low close-up of shoes + hands: big scale at bottom-left
shoe = L.draw_character(L.pose_tie_shoe(), "running", "focus")
b.append(L.place(shoe, 520, 1010, 1.22))
# motion cue
b.append(f'<rect x="40" y="40" width="360" height="64" rx="10" fill="#000" opacity="0.45"/>'+L.text(60,82,"OUTDOOR — warm-up",22,"#FFFFFF","bold"))
b.append(label("P02 · LACE UP — low close-up laces → medium-wide warm-up", "0:35–1:05", "0:30"))
B["P02"] = (b, "cut")

# ================================================== P03  The miles (1:05-1:55)
b = []
b.append(S.sky("#CFE0E8", "#EDF0E6", 620))
b.append(S.sun(1250, 200, 80))
b.append(S.cloud(1000, 150, 1.0))
b.append(S.cloud(350, 110, 0.7))
b.append(S.city(0, 640, 0.85))
b.append(S.road_path(660, 900, "#C9BFA9"))
b.append(S.fence(660, 0, W, 80))
b.append(S.tree(150, 690, 1.2))
b.append(S.tree(1480, 660, 1.1))
b.append(S.bush(1330, 700, 0.9))
# runner mid-stride, screen direction RIGHT
runner = L.draw_character(L.pose_run("pass"), "running", "effort")
b.append(L.place(runner, 700, 800, 0.80))
b.append(S.motion_lines(410, 610, 3, 130, 40, "#FFFFFF"))
b.append(L.text(60, 70, "THE MILES — easy pace", 30, "#30343A", "bold"))
b.append(label("P03 · THE MILES — side tracking → environmental wide → effort close-up", "1:05–1:55", "0:50"))
B["P03"] = (b, "cut")

# ================================================== P04  The craft (1:55-3:15)
b = []
b.append(S.barbershop_bg())
b.append(S.customer_back(560, 640, 1.0))
# barber standing right of chair, facing left; flip so he faces the customer
barber = L.draw_character(L.pose_barber(), "work", "focus", ("tool", "comb"))
b.append(L.place(barber, 900, 860, 0.95, flip=True))
# small standing mirror / tool tray
b.append('<rect x="1220" y="560" width="230" height="14" rx="6" fill="#6E553B" stroke="#2B2A2E" stroke-width="3"/>')
for i,c in enumerate(["#C66A43","#23463B","#B68B63","#30343A"]):
    b.append(f'<rect x="{1240+i*52}" y="{520}" width="30" height="42" rx="5" fill="{c}" stroke="#2B2A2E" stroke-width="2"/>')
b.append(L.text(62, 70, "THE CRAFT — shop interior, skilled service", 30, "#30343A", "bold"))
b.append(label("P04 · THE CRAFT — establishing wide → hand/tool inserts → OTS → detail", "1:55–3:15", "1:20"))
B["P04"] = (b, "cut")

# ================================================== P05  A small break (3:15-4:00)
b = []
b.append(S.barbershop_bg())
b.append(S.person_simple(430, 860, 0.92, "#B68B63", "#30343A"))
# Maeviro stands right, holding phone
b.append(L.place(L.draw_character(L.pose_phone(), "work_open", "greet", ("phone_hand",)), 1040, 860, 0.92))
b.append(S.phone_ui_small(1180, 330, 0.34, "today"))
b.append(f'<line x1="1128" y1="300" x2="1150" y2="380" stroke="#30343A" stroke-width="3" stroke-dasharray="6 6" opacity="0.6"/>')
b.append(L.text(62, 70, "A SMALL BREAK — friend asks about the project", 30, "#30343A", "bold"))
b.append(label("P05 · A SMALL BREAK — medium two-shot → phone insert → reaction", "3:15–4:00", "0:45"))
B["P05"] = (b, "cut")

# ================================================== P06  The bug (4:00-5:05)
b = []
b.append('<rect x="0" y="0" width="1600" height="900" fill="#EDE6D6"/>')
b.append(S.window(1180, 80, 330, 290, "#F3F0E4"))
b.append('<rect x="0" y="600" width="1600" height="300" fill="#C9B79A"/>')
# desk
b.append(S.desk_setup(800, 620, 1.0, lamp=False, laptop=True, phone=False, night=False))
# seated Maeviro, over-shoulder-ish: placed left, holding phone with bug screen
b.append(L.place(L.draw_character(L.pose_sit_phone(), "everyday", "curious", ("phone_hand",)), 390, 880, 0.86))
# big screen insert top-right
b.append(f'<rect x="760" y="90" width="440" height="520" rx="26" fill="#30343A" stroke="{INK}" stroke-width="5"/>')
b.append(f'<rect x="776" y="116" width="408" height="470" rx="18" fill="#F7F4EC"/>')
from maeviro_scene_ui import ui_bug_compact
b.append(ui_bug_compact(776, 116, 408, 470))
b.append(f'<line x1="840" y1="610" x2="760" y2="420" stroke="#30343A" stroke-width="3" stroke-dasharray="7 7" opacity="0.5"/>')
b.append(L.text(62, 70, "THE BUG — feature fails; reproduce & note next step", 30, "#30343A", "bold"))
b.append(label("P06 · THE BUG — over-shoulder app view → screen insert → focused reaction", "4:00–5:05", "1:05"))
B["P06"] = (b, "cut")

# ================================================== P07  The day catches up (5:05-6:10)
b = []
b.append('<rect x="0" y="0" width="1600" height="900" fill="#232830"/>')
b.append('<rect x="0" y="620" width="1600" height="280" fill="#2B313A"/>')
b.append(S.window(1150, 90, 350, 300, "#3C4654"))
b.append('<rect x="1150" y="90" width="350" height="300" rx="6" fill="none" stroke="#4E5A69" stroke-width="12"/>')
b.append('<line x1="1325" y1="90" x2="1325" y2="390" stroke="#4E5A69" stroke-width="8"/>')
# lamp pool
b.append('<ellipse cx="1040" cy="440" rx="300" ry="220" fill="#FFD9A0" opacity="0.12"/>')
# desk + laptop glow
b.append(S.desk_setup(900, 640, 1.0, lamp=True, laptop=True, phone=False, night=True))
# (lamp pole connects desk to shade; beam anchored at shade)
# seated Maeviro, tired, right of desk area; use side-ish seated
b.append(L.place(L.draw_character(L.pose_sit_phone(), "everyday", "fatigue", ("phone_hand",)), 520, 900, 0.88))
b.append(L.text(62, 70, "THE DAY CATCHES UP — night, focus slips", 30, "#E8DDC7", "bold"))
b.append(L.text(62, 108, "screen light is restrained — no neon cyberpunk", 18, "#E8DDC7", "normal", opacity=0.55))
b.append(label("P07 · THE DAY CATCHES UP — wide night interior → medium profile → tired hands", "5:05–6:10", "1:05"))
B["P07"] = (b, "cut")

# ================================================== P08  Choose the next step (6:10-7:10)
b = []
b.append('<rect x="0" y="0" width="1600" height="900" fill="#232830"/>')
b.append('<rect x="0" y="620" width="1600" height="280" fill="#2B313A"/>')
b.append(S.desk_setup(1050, 660, 0.95, lamp=True, laptop=True, phone=False, night=True))
b.append(L.place(L.draw_character(L.pose_sit_phone(), "everyday", "determine", ("phone_hand",)), 560, 890, 0.84))
b.append(S.phone_ui_small(250, 330, 0.42, "nextstep"))
b.append(L.text(62, 70, "CHOOSE THE NEXT STEP — write one clear next action; save; close", 30, "#E8DDC7", "bold"))
b.append(label("P08 · CHOOSE THE NEXT STEP — close-up hands writing a note → medium still frame", "6:10–7:10", "1:00"))
B["P08"] = (b, "cut")

# ================================================== P09  Prepare for tomorrow (7:10-8:05)
b = []
b.append('<rect x="0" y="0" width="1600" height="900" fill="#2A2F38"/>')
b.append('<rect x="0" y="640" width="1600" height="260" fill="#333A44"/>')
# four inserts arranged as a row of 4 cards
cards = [60, 440, 820, 1200]; cw = 340
for i,cx in enumerate(cards):
    b.append(f'<rect x="{cx}" y="130" width="{cw}" height="560" rx="20" fill="#3A404B" stroke="#586170" stroke-width="3"/>')
    b.append(L.text(cx+20, 176, ["1 · SHOES BY DOOR","2 · WORK SHIRT","3 · WATCH CHARGING","4 · PHONE SET ASIDE"][i], 17, "#E8DDC7", "bold"))
# 1 shoes
b.append(S.shoe_pair(cards[0]+170, 560, 0.62, "#C66A43", "#E8DDC7"))
b.append(f'<rect x="{cards[0]+60}" y="600" width="220" height="60" rx="8" fill="#4A5563"/>')
b.append(L.text(cards[0]+170, 640, "by the door", 15, "#C9D2DA", "normal", "middle", 0.75))
# 2 shirt
b.append(S.folded_shirt(cards[1]+170, 520, 0.86))
b.append(L.text(cards[1]+170, 640, "laid out for 09:00", 15, "#C9D2DA", "normal", "middle", 0.75))
# 3 watch charging
b.append(S.charging_puck(cards[2]+170, 540, 0.95))
b.append(L.text(cards[2]+170, 640, "charging on the desk", 15, "#C9D2DA", "normal", "middle", 0.75))
# 4 phone set aside (dark screen)
b.append(S.phone_ui_small(cards[3]+170, 400, 0.42, "dim", rot=0))
b.append(L.text(cards[3]+170, 640, "set aside, screen off", 15, "#C9D2DA", "normal", "middle", 0.75))
b.append(L.text(62, 70, "PREPARE FOR TOMORROW — practical prep, not a victory montage", 30, "#E8DDC7", "bold"))
b.append(label("P09 · PREPARE FOR TOMORROW — inserts with restrained match cuts", "7:10–8:05", "0:55"))
B["P09"] = (b, "cut")

# ================================================== P10  One more step (8:05-9:00)
b = []
b.append(S.sky("#F2E2C8", "#F7EFE0", 640))
b.append(S.sun(1180, 220, 90, "#FFE7B0"))
b.append(S.cloud(980, 170, 0.9))
b.append(S.city(0, 660, 0.85))
b.append(S.road_path(680, 900, "#D2C5AC"))
b.append(S.fence(680, 0, W, 80))
b.append(S.tree(1470, 700, 1.15))
b.append(S.bush(1500, 740, 0.8))
# rear three-quarter, walking away / looking forward
b.append(L.place(L.draw_character_generic(L.pose_walk(), "everyday", "neutral", "threeq_rear", ground=True), 700, 880, 0.95))
b.append(L.text(62, 70, "ONE MORE STEP — forward space ahead; no triumph pose", 30, "#30343A", "bold"))
b.append(L.text(62, 112, "“Belum selesai. Tapi setidaknya sudah mulai.”", 22, "#30343A", "normal", opacity=0.7))
b.append(label("P10 · ONE MORE STEP — rear three-quarter / wide closing frame", "8:05–9:00", "0:55"))
B["P10"] = (b, "fade-to-black")

# ---------- render each panel with a top strip header
for k,(parts,trans) in B.items():
    body = "".join(parts)
    svg = L.svg_doc(W, H, body)
    to_png(svg, f"{OUT}MAEVIRO_EP01_SB_{k}_v002.png", 1600)
    print("built", k)
