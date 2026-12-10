#!/usr/bin/env python3
"""按 UI_FONT / MONO_FONT / FOOT_FONT / FOOT_SIZE 套用字体"""
import os, re, sys

ui, mono, foot, size = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
home = os.path.expanduser("~")

# 1) waybar：第一条 font-family = UI，第二条 = 数值模块用的等宽
p = os.path.join(home, ".config/waybar/style.css")
lines = open(p).read().splitlines(keepends=True)
count = 0
for i, ln in enumerate(lines):
    if "font-family:" in ln:
        count += 1
        indent = ln[:len(ln) - len(ln.lstrip())]
        if count == 1:
            lines[i] = f'{indent}font-family: "{ui}", "Noto Sans CJK SC", sans-serif;\n'
        else:
            lines[i] = f'{indent}font-family: "{mono}", "Noto Sans Mono CJK SC", monospace;\n'
open(p, "w").write("".join(lines))
print(f"waybar: UI={ui}  MONO={mono}")

# 2) foot：字体 + 字号
fp = os.path.join(home, ".config/foot/foot.ini")
s = open(fp).read()
s = re.sub(r"^font=.*$", f"font={foot}:size={size}", s, flags=re.M)
open(fp, "w").write(s)
print(f"foot:  {foot} {size}pt")
