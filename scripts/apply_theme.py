#!/usr/bin/env python3
"""套用 sway 窗口主题块与 foot 配色块"""
import os, re, sys
d = sys.argv[1]
home = os.path.expanduser("~")

cfg = os.path.join(home, ".config/sway/config")
theme = open(os.path.join(d, "sway-theme")).read().strip()
s = open(cfg).read()
new = "# >>> THEME-BLOCK\n" + theme + "\n# <<< THEME-BLOCK"
open(cfg, "w").write(re.sub(r"# >>> THEME-BLOCK.*?# <<< THEME-BLOCK", new, s, flags=re.S))

fp = os.path.join(home, ".config/foot/foot.ini")
fc = open(os.path.join(d, "foot-colors.ini")).read().strip()
f = open(fp).read()
nf = "# >>> FOOT-COLORS\n" + fc + "\n# <<< FOOT-COLORS"
open(fp, "w").write(re.sub(r"# >>> FOOT-COLORS.*?# <<< FOOT-COLORS", nf, f, flags=re.S))
print("sway 主题块 + foot 配色已更新")
