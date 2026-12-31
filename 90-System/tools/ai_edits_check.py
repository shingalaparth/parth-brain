"""Warn when D: 'Ai edits' stops following its layout (50-How-To: ai-edits-folder-layout).
usage: python 90-System/tools/ai_edits_check.py   -> exit 0 clean, 1 something is out of place"""
import os
import sys

A = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits"
BRANDS = ["1 Diorin", "2 MLabs", "3 Personal"]
TOP = ["0 TO CHECK", *BRANDS, "8 Shared", "9 Archive"]

if not os.path.isdir(A):
    sys.exit("Ai edits folder not found: " + A)

problems = []
for e in os.scandir(A):
    if e.is_dir() and e.name not in TOP:
        problems.append(f"new folder at the top: {e.name} -> move it under a brand")
    elif e.is_file() and e.name != "README.txt":
        problems.append(f"loose file at the top: {e.name}")
for brand in BRANDS:
    for e in os.scandir(os.path.join(A, brand)):
        if e.is_file():
            problems.append(f"loose file in {brand}: {e.name} -> put it in a job folder")

waiting = sum(len(f) for _, _, f in os.walk(os.path.join(A, "0 TO CHECK")))
print(f"0 TO CHECK: {waiting} file(s) waiting for Parth")
for p in problems:
    print("WARNING " + p)
print("layout ok" if not problems else f"{len(problems)} thing(s) out of place")
sys.exit(1 if problems else 0)
