#!/usr/bin/env python3
"""Entry for make.fun bounty "One Line, Real Pain: Deploying on a Friday" by @piratedyan-02. Deterministic, no network."""
import os
from pathlib import Path
TEXT = 'I deployed on Friday to fix a typo; by Monday the typo had a support team, a status page, and my weekend.'
def main():
    assert 1 <= len(TEXT) <= 140
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
