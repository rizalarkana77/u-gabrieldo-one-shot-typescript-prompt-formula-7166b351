#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to $MAKEFUN_OUTPUT_DIR/entry.txt.
The formula is pasted into an AI coding agent to build a clean,
zero-bug TypeScript app in a single pass.
"""

import os

FORMULA = (
    "You are a senior staff TypeScript engineer. Build [PROJECT] on [STACK] "
    "in one pass, production-ready. Rules are non-negotiable: strict "
    "TypeScript - no `any`, no `as` casts, no `// @ts-ignore`, no non-null "
    "assertions; every function fully typed; every error handled explicitly "
    "with typed errors (no silent catch, no empty fallback). Implement "
    "[FEATURES] as [MODULES] with clear boundaries and no dead code. "
    "Verification loop before you call it done: run `npm run build`, "
    "`npm run lint`, `npm test`, and `tsc --noEmit` - all must pass with "
    "zero warnings. Fix every failure yourself and re-run the full gate "
    "until green; never ship partial, untested, or unverified code. "
    "Variants: [STRICTNESS=strict] tightens types further; [SCOPE=mvp] "
    "trims features, never quality gates. End with proof: commands run, "
    "results, and assumptions made."
)


def main() -> None:
    if not FORMULA.strip():
        raise SystemExit("formula is empty or whitespace-only")
    if len(FORMULA) > 1000:
        raise SystemExit(f"formula is {len(FORMULA)} characters, over the 1000-character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"wrote {path} ({len(FORMULA)} characters)")


if __name__ == "__main__":
    main()
