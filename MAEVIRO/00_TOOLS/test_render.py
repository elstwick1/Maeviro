import sys; sys.path.insert(0,'.')
import maeviro_lib as L, subprocess

def render(svg, out):
    p = out + ".svg"
    open(p,"w").write(svg)
    subprocess.run(["rsvg-convert","-w","900","-o",out,p],check=True)

body = ""
body += L.place(L.draw_character(L.pose_stand(), "everyday"), 300, 900, 0.95)
body += L.place(L.draw_character(L.pose_phone(), "work"), 650, 900, 0.95)
svg = L.svg_doc(1000, 1000, body, L.PAL["bg"])
render(svg, "/tmp/test1.png")
print("ok")
