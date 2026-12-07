"""Run every slide demo and build solution in order and report which ones worked.

    python run_all_demos.py

s28_traceback.py crashes on purpose (it is the traceback-reading demo), so it is
expected to fail. The async demos take a few seconds each because they sleep.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED_TO_FAIL = {"s28_traceback.py"}

scripts = sorted((ROOT / "slide_demos").glob("s*.py"))
scripts += sorted((ROOT / "builds").glob("build[123]_*/solution.py"))

results = []
for script in scripts:
    rel = script.relative_to(ROOT)
    print(f"\n===== {rel} =====")
    proc = subprocess.run([sys.executable, str(script)], cwd=ROOT, capture_output=True, text=True)
    print(proc.stdout.rstrip())
    if proc.stderr:
        print(proc.stderr.rstrip().splitlines()[-1])
    ok = (proc.returncode != 0) if script.name in EXPECTED_TO_FAIL else (proc.returncode == 0)
    results.append((rel, ok))

# Build 4 is a package, so run it as a module from its own folder
bot = ROOT / "builds" / "build4_project" / "solution" / "support_bot"
print("\n===== builds/build4_project/solution/support_bot (python -m app.main) =====")
proc = subprocess.run([sys.executable, "-m", "app.main"], cwd=bot, capture_output=True, text=True)
print(proc.stdout.rstrip() or proc.stderr.rstrip())
results.append((Path("builds/build4_project/solution/support_bot"), proc.returncode == 0))

print("\n===== Summary =====")
for rel, ok in results:
    print(f"{'OK  ' if ok else 'FAIL'} {rel}")
print(f"\n{sum(ok for _, ok in results)}/{len(results)} behaved as expected")
