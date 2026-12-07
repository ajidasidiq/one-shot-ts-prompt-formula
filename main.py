#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — make.fun entry.

Writes the reusable prompt formula to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). No network, no side effects beyond
the single output file.
"""

import os
import stat
from pathlib import Path

ENTRY = """You are a senior TypeScript engineer. Build [APP] in one pass — complete, runnable, not a skeleton.

STRICT TYPES (non-negotiable): strict mode on; every function, prop and return typed; no any, no unknown casts, no @ts-ignore, no eslint-disable. Unsure of a shape? Use a discriminated union or branded type — never loosen it to compile.

ERRORS: handle every failure explicitly: a typed Result or a thrown Error with a clear message; no silent catch, no swallowed rejection. Reject bad input at the boundary.

TESTS: a test for every public function and error branch; all green.

GATE: `npm run build` and `npm run lint` must both exit 0, zero warnings. If either fails, fix the code — never the gate.

VERIFY BEFORE YOU CALL IT SHIPPED: run the app end to end, every feature and error path, then show proof: build log, lint log, test results, what you ran and the outcome. No proof, no ship.

VARIANTS: [STRICT] = all of the above; [QUICK] = same rules, tests only for the public API. Fill [APP]."""


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    os.chmod(target, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
