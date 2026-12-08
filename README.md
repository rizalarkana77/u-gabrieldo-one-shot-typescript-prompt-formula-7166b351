# One-Shot TypeScript Prompt Formula

[![make.fun bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rizalarkana77/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/rizalarkana77/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula for an AI coding agent to ship a clean,
zero-bug TypeScript app in one pass. This is a [make.fun](https://make.fun)
bounty entry for the "One-Shot TypeScript Prompt Formula" competition.

## What it does

`main.py` (Python 3, standard library only) writes the formula to
`$MAKEFUN_OUTPUT_DIR/entry.txt`. Paste the formula into an AI coding
agent, fill in `[PROJECT]`, `[STACK]`, `[FEATURES]`, and `[MODULES]`, and
the agent builds the app in a single pass — strict TypeScript, no `any`,
no casts, no ignored errors, and a full verification loop
(`npm run build`, `npm run lint`, `npm test`, `tsc --noEmit`) that must
pass with zero warnings before the work is called done.

## Usage

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The output is deterministic: every run produces the same 831-character
formula, UTF-8, well within the 1–1000 character entry gate.

## License

MIT — see [LICENSE](LICENSE).
