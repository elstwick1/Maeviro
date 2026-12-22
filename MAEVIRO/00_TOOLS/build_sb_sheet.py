import sys; sys.path.insert(0,'.')
from PIL import Image, ImageDraw, ImageFont
import os

SRC = "../07_CORRECTIONS/"
OUT = "../05_STORYBOARD/MAEVIRO_EP01_STORYBOARD_BOARD_v002.png"
panels = [
 ("P01","A DAY BEGINS","0:00–0:35","insert CU phone → medium wake"),
 ("P02","LACE UP","0:35–1:05","low CU laces → medium-wide warm-up"),
 ("P03","THE MILES","1:05–1:55","side tracking → wide → effort CU"),
 ("P04","THE CRAFT","1:55–3:15","wide → hand/tool inserts → OTS"),
 ("P05","A SMALL BREAK","3:15–4:00","two-shot → phone insert → reaction"),
 ("P06","THE BUG","4:00–5:05","OTS app view → screen insert"),
 ("P07","THE DAY CATCHES UP","5:05–6:10","wide night → profile → tired hands"),
 ("P08","CHOOSE THE NEXT STEP","6:10–7:10","CU hands → medium still frame"),
 ("P09","PREPARE FOR TOMORROW","7:10–8:05","inserts, restrained match cuts"),
 ("P10","ONE MORE STEP","8:05–9:00","rear 3/4 / wide closing frame"),
]

def load_font(sz, bold=False):
    for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf" % ("-Bold" if bold else ""),
              "/usr/share/fonts/truetype/liberation/LiberationSans%s.ttf" % ("-Bold" if bold else "")]:
        if os.path.exists(p): return ImageFont.truetype(p, sz)
    return ImageFont.load_default()

W, H = 3000, 5400
sheet = Image.new("RGB", (W, H), "#F2EDE2")
d = ImageDraw.Draw(sheet)
f_title = load_font(58, True); f_sub = load_font(26); f_lab = load_font(26, True); f_small = load_font(21)

d.text((70, 50), "MAEVIRO: ONE MORE STEP — Episode 01: Sebelum Hari Berakhir", font=f_title, fill="#30343A")
d.text((70, 126), "PILOT STORYBOARD — consolidated board · v002 · 10 panels · 9:00 total · PROVISIONAL, not canon-locked", font=f_sub, fill="#30343A")
d.text((W-70, 70), "NAREVHAN / MAEVIRO", font=f_sub, fill="#6B6B6B", anchor="ra")
d.line([(70, 176), (W-70, 176)], fill="#30343A", width=3)

margin = 70; gap = 34
cw = (W - 2*margin - gap) // 2   # 2 col
ch = int(cw * 9 / 16)            # 16:9
top = 220

for i,(pid, title, dur, desc) in enumerate(panels):
    col = i % 2; row = i // 2
    x = margin + col*(cw+gap); y = top + row*(ch + 190)
    img = Image.open(f"{SRC}MAEVIRO_EP01_SB_{pid}_v002.png").convert("RGB").resize((cw, ch), Image.LANCZOS)
    sheet.paste(img, (x, y))
    d.rectangle([x, y, x+cw-1, y+ch-1], outline="#30343A", width=3)
    # caption block
    d.text((x+6, y+ch+14), f"{pid} · {title}", font=f_lab, fill="#30343A")
    d.text((x+cw-6, y+ch+14), dur, font=f_lab, fill="#30343A", anchor="ra")
    d.text((x+6, y+ch+52), desc, font=f_small, fill="#55555A")

# footer strip
fy = top + 5*(ch+190) - 40
d.rectangle([margin, fy, W-margin, fy+150], fill="#1E2228")
d.text((margin+28, fy+20), "SHOT TIMING (doc 50 §4)", font=load_font(24, True), fill="#F3EEE2")
t = "P01 0:35  ·  P02 0:30  ·  P03 0:50  ·  P04 1:20  ·  P05 0:45  ·  P06 1:05  ·  P07 1:05  ·  P08 1:00  ·  P09 0:55  ·  P10 0:55  =  9:00"
d.text((margin+28, fy+62), t, font=load_font(24), fill="#D8D2C4")
d.text((margin+28, fy+104), "Screen direction: P03 runner moves → right.  P04–P05 shop interior.  P06–P09 night workspace.  Panel illustrations are vector/zero-credit (see QA report).", font=load_font(21), fill="#A9A497")

sheet.save(OUT)
print("saved", OUT, sheet.size)
