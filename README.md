# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/ajidasidiq/one-shot-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/ajidasidiq/one-shot-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

An entry for the [make.fun](https://make.fun) bounty **One-Shot TypeScript Prompt Formula** — a reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in a single pass.

## What it does

`main.py` writes one prompt formula to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`). The formula sets the agent's role, spells out concrete engineering constraints (strict typing with no escape hatches, explicit error handling, tests, a clean build and lint gate named as non-negotiable), gives a verification loop with the proof the agent must show before calling the app shipped, and stays reusable across projects through the `[APP]` placeholder and `[STRICT]` / `[QUICK]` variants.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

No network, no dependencies, exits 0.

## Bounty

- Competition: [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) on [make.fun](https://make.fun)
- Prize: $2 total, 10 places

## License

MIT — see [LICENSE](LICENSE).
