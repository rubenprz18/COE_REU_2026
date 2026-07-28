#!/usr/bin/env python3
"""Generate the published deck (index.html) from the annotated working copy.

talk_outline.html is the local drafting copy -- it carries "need from you"
reminder boxes and bracketed placeholders, and is deliberately gitignored.
This script strips those so nothing half-finished ends up on a public page.

Usage:  python3 build_public.py
"""
import re
import sys
import pathlib

SRC = pathlib.Path("talk_outline.html")
DST = pathlib.Path("index.html")

if not SRC.exists():
    sys.exit(f"{SRC} not found -- run this from the repository root.")

src = SRC.read_text(encoding="utf-8")

# 1. Remove every "need from you" block. These are hidden behind the N toggle,
#    but on a public repo the HTML source is readable, so hiding is not enough.
src, n_todo = re.subn(r'[ \t]*<div class="todo">.*?</div>\s*\n', "", src, flags=re.S)

# 2. Title slide: drop the bracketed mentor / grant placeholder line.
src, n_by = re.subn(
    r'<div class="byline">R\. Perez · Coe College<br><span style="opacity:\.7">.*?</span></div>',
    '<div class="byline">R. Perez · Coe College</div>',
    src, flags=re.S)

# 3. Summary slide: drop the bracketed "Next:" bullet.
src, n_next = re.subn(
    r'[ \t]*<li>Next: \[one concrete continuation per thread\]</li>\s*\n', "", src)

# 4. Acknowledgments: turn a note-to-self into a statement.
src, n_nsf = re.subn(
    r"<li>NSF grant acknowledgment — exact wording and number</li>",
    "<li>National Science Foundation support</li>", src)

# 5. Drop the now-unused .todo CSS.
src = src.replace(",.todo{display:none;}", "{display:none;}")
src = src.replace("body.shownotes .notes,body.shownotes .todo{", "body.shownotes .notes{")
src = re.sub(r"[ \t]*body\.shownotes \.todo\{[^}]*\}\n", "", src)
src = src.replace(".notes b,.todo b{", ".notes b{")

DST.write_text(src, encoding="utf-8")

# Verify nothing draft-ish survived.
leftover_todo = src.count("todo")
leftover_need = src.count("Need from you")
# Ignore JS array indexing like slides[idx] when hunting for [placeholders].
leftover_brackets = len(re.findall(r"\[[a-z]", re.sub(r"<script>.*?</script>", "", src, flags=re.S)))

print(f"todo blocks removed : {n_todo}")
print(f"byline fixed        : {n_by}")
print(f"next-bullet removed : {n_next}")
print(f"nsf bullet reworded : {n_nsf}")
print(f"-> wrote {DST}")

if leftover_todo or leftover_need or leftover_brackets:
    sys.exit(f"FAIL: todo={leftover_todo} need={leftover_need} brackets={leftover_brackets}")
print("clean: no todo blocks, no reminder text, no bracketed placeholders")
