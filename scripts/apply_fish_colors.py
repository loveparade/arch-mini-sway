#!/usr/bin/env python3
"""把 <preset>/fish-colors.fish 写进 config.fish 的标记块"""
import os, re, sys
theme_dir = sys.argv[1]
frag = open(os.path.join(theme_dir, "fish-colors.fish")).read().strip()
cfg = os.path.expanduser("~/.config/fish/config.fish")
s = open(cfg).read()
block = "# >>> FISH-COLORS\n" + frag + "\n# <<< FISH-COLORS\n"
if re.search(r"# >>> FISH-COLORS.*?# <<< FISH-COLORS", s, re.S):
    s = re.sub(r"# >>> FISH-COLORS.*?# <<< FISH-COLORS\n?", block, s, flags=re.S)
else:
    s = s.rstrip() + "\n\n" + block
open(cfg, "w").write(s)
print(f"fish 配色已更新: {os.path.basename(theme_dir)}")
