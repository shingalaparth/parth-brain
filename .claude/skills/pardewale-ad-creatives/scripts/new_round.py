"""Make the folder for a new Pardewale video round and copy the build scripts into it.
usage: python new_round.py "Pardewale videos round 3" [--base <Pardewale client folder>] [--into <parent folder>]
"""
import argparse, os, shutil, sys

SKILL = os.path.dirname(os.path.abspath(__file__))
BASE = r"D:\Exported video from capcut\1 Mehul_labs\Ai edits\2 MLabs\Clients\Pardewale"

ap = argparse.ArgumentParser()
ap.add_argument("name")
ap.add_argument("--base", default=BASE, help="client folder that holds Data\\")
ap.add_argument("--into", help="where to create the round (default: the client folder)")
a = ap.parse_args()

job = os.path.join(a.into or a.base, a.name)
if os.path.exists(job):
    sys.exit(f"already exists, nothing changed: {job}")
for sub in [r"1 Footage\AI b-roll", r"1 Footage\website", "2 References", r"3 Voice\final", "4 Final", "_build"]:
    os.makedirs(os.path.join(job, sub))
build = os.path.join(job, "_build")
for src, dst in [("engine.py", "engine.py"), ("make.py", "make.py"), ("capture_site.py", "capture_site.py"),
                 ("specs_round2.py", "specs.py")]:
    shutil.copy2(os.path.join(SKILL, src), os.path.join(build, dst))
logo = os.path.join(a.base, "Data", "logo.jpg")
if os.path.exists(logo):
    shutil.copy2(logo, os.path.join(build, "logo.jpg"))
else:
    print("MISSING logo:", logo)
print("made", job)
if a.into:
    print(f'footage from Data needs: set PW_BASE="{a.base}"')
