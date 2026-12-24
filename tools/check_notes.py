"""Checks the format of every note and what the repository would make public. usage: python3 tools/check_notes.py [text that must not appear ...]"""
import pathlib, re, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SECTIONS = ["## Summary", "## Exact statement", "## What this does not show", "## Related work and other names", "## Main idea",
            "## What failed on the way", "## Open questions, and where to look for an error", "## How to check it", "# Full proof"]
LABELS = ["Measured", "Argued", "Unreviewed proof, AI-checked", "Formally verified", "Withdrawn"]
bad = []
readme = (ROOT/"README.md").read_text()
notes = sorted((ROOT/"notes").glob("*.md"))
for p in notes:
    t = p.read_text(); lines = t.splitlines(); at = -1
    for s in SECTIONS:
        i = lines.index(s) if s in lines else -1
        if i <= at: bad.append(f"{p.name}: section missing or out of order: {s}")
        at = max(at, i)
    m = re.search(r"^> \*\*Status: (.+?)\.\*\*", t, re.M)
    if not m or m[1].lower() not in [l.lower() for l in LABELS]: bad.append(f"{p.name}: status label not in the README list")
    row = next((l for l in readme.splitlines() if f"(notes/{p.name})" in l), None)
    if row is None: bad.append(f"{p.name}: not linked from README.md")
    elif m and not row.lower().rstrip(" |").endswith(m[1].lower()): bad.append(f"{p.name}: README shows another status")
    math = re.findall(r"\$`(.+?)`\$", t) + re.findall(r"^```math\n(.*?)\n```$", t, re.M | re.S)
    for f in math:
        if re.search(r"[<>]|\\operatorname", f): bad.append(f"{p.name}: GitHub may break this formula, use \\lt, \\gt and \\mathrm: {f[:60]}")
    if re.search(r"\$`[^`\n]*&[^`\n]*`\$", t): bad.append(f"{p.name}: put matrices and other formulas with & in a math block")
    if re.search(r"(?<!\$)\$(?![$`])[^$`\n]+\$", t.replace("`$", "")): bad.append(f"{p.name}: write inline formulas as $`...`$, not $...$")
    if len(p.stem.split("-")) < 4: bad.append(f"{p.name}: file name too short to be found by search")
if (ROOT/".git").exists():
    names = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-co", "--exclude-standard"], capture_output=True, text=True, check=True).stdout.split("\n")
    files = [ROOT/n for n in names if n and (ROOT/n).is_file()]
else: files = [p for p in ROOT.rglob("*") if p.is_file() and p.name not in ("CLAUDE.md", "TODO.md") and "__pycache__" not in p.parts]
for p in files:
    if p.name == "LICENSE" or p == pathlib.Path(__file__).resolve(): continue
    try: t = p.read_text()
    except UnicodeDecodeError: bad.append(f"{p.relative_to(ROOT)}: binary file"); continue
    for w in ["/home/", "/tmp/", "scratchpad", *sys.argv[1:]]:
        if w.lower() in t.lower(): bad.append(f"{p.relative_to(ROOT)}: contains {w!r}")
    if re.search(r"[\w.+-]+@[\w-]+(\.[\w-]+)*\.[a-z]{2,}\b", t): bad.append(f"{p.relative_to(ROOT)}: contains an email address")
    if p.suffix == ".md" and p.name != "TEMPLATE.md":
        for l in re.findall(r"\]\((?!https?:|#)([^)#]+)", t):
            if not (p.parent/l).exists(): bad.append(f"{p.relative_to(ROOT)}: broken link {l}")
print("\n".join(bad) or f"OK: {len(notes)} note(s), {len(files)} files"); sys.exit(bool(bad))
