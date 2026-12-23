#!/usr/bin/env python3
"""Makes ui-strings.txt: every string literal in the shipped app's Swift source, one per line.
The build checks each **bold** button or screen name in the help pages against it.

    python3 tools/wildcat/ui_strings.py <app source folder> [<core source folder> ...]

Run it against the source of the version on the App Store (the public wildcat-mesh repository).
"""
import re, sys
from pathlib import Path

lit = re.compile(r'"((?:[^"\\\n]|\\.)*)"')
out = set()
for root in sys.argv[1:]:
    for f in Path(root).rglob("*.swift"):
        if "Tests" in f.parts:
            continue
        text = f.read_text(errors="ignore")
        # multi-line literals: fold """ ... """ to one line each
        for block in re.findall(r'"""\n(.*?)"""', text, re.S):
            out.add(" ".join(x.strip().rstrip("\\").strip() for x in block.split("\n")).strip())
        text = re.sub(r'"""\n.*?"""', '""', text, flags=re.S)
        for m in lit.finditer(text):
            s = m.group(1).replace('\\"', '"').replace("\\n", " ")
            s = re.sub(r"\\\((?:[^()]|\([^()]*\))*\)", "…", s)
            if len(s) >= 2:
                out.add(s)
Path(__file__).with_name("ui-strings.txt").write_text("\n".join(sorted(out)) + "\n")
print(len(out), "strings")
