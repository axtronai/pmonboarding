#!/usr/bin/env python3
"""Report how much context the onboarder takes. Rough tokens = characters / 4.

    python -I _tools/size.py

Prints three totals:
  - onboarder: what README tells people to upload (root contract files + reference/)
  - whole repo: what lands in a Claude project if someone drops in everything (text files only)
  - largest single route: AGENTS.md + guardrails + identity + rules + reference/CONTEXT.md + the
    biggest reference file. ICM's rule of thumb is under about 8,000 tokens per step.
Exit 1 if the largest route exceeds 8,000. Standard library only.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEXT = {".md", ".py", ".txt", ".csv", ".json", ".yml", ".yaml"}
tok = lambda p: len(p.read_text(encoding="utf-8", errors="ignore")) // 4

core = [ROOT / n for n in ("identity.md", "guardrails.md", "rules.md", "examples.md")]
ref = sorted((ROOT / "reference").rglob("*.md"))
onboarder = core + ref
everything = [p for p in ROOT.rglob("*") if p.is_file() and ".git" not in p.parts and p.suffix in TEXT]

route_base = [ROOT / "AGENTS.md", ROOT / "guardrails.md", ROOT / "identity.md", ROOT / "rules.md", ROOT / "reference" / "CONTEXT.md"]
biggest = max((p for p in ref if p.name not in {"CONTEXT.md", "_index.md"}), key=tok)
route = sum(tok(p) for p in route_base) + tok(biggest)

print(f"onboarder (upload set): {sum(tok(p) for p in onboarder):>7,} tokens in {len(onboarder)} files")
print(f"whole repo (text files): {sum(tok(p) for p in everything):>7,} tokens in {len(everything)} files")
print(f"largest single route:    {route:>7,} tokens (base + {biggest.relative_to(ROOT).as_posix()})")
print()
for p in sorted(onboarder, key=tok, reverse=True)[:8]:
    print(f"  {tok(p):>6,}  {p.relative_to(ROOT).as_posix()}")
if route > 8000:
    print("\nFAIL: largest route is over 8,000 tokens. Split the biggest file or tighten the contract.")
    sys.exit(1)
print("\npass: every route is under 8,000 tokens")
