import subprocess, os
def to_png(svg, out_png, width=None):
    svg_path = out_png[:-4] + ".svg"
    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    open(svg_path, "w").write(svg)
    cmd = ["rsvg-convert"]
    if width: cmd += ["-w", str(width)]
    cmd += ["-o", out_png, svg_path]
    subprocess.run(cmd, check=True)
    return out_png
