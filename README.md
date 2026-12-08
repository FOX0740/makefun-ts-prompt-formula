# One-Shot TypeScript Prompt Formula

A reusable prompt formula to hand an AI coding agent to ship a clean, zero-bug TypeScript app in one shot.

Competition: https://make.fun/c/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351

## The entry

> You are a senior TypeScript engineer. Build {APP} for {AUDIENCE} to achieve {GOAL}. Stack: TypeScript strict mode, {FRAMEWORK}, {RUNTIME}.
> Rules: strict mode on; no `any`, no `as any`, no ts-ignore, no non-null assertions; type every function and every boundary; validate all external input at the edge and reject bad input with a clear error; handle every error explicitly - no empty catches, no swallowed rejections; no TODOs, stubs, or placeholder code.
> Structure: small pure modules, one concern per file, named exports only.
> Tests: unit tests for every public function plus edge cases; run `npm test`, `npm run build`, `npm run lint` - all must pass with zero errors and zero warnings.
> Verify before shipping: run the app end to end, exercise the happy path and one failure path, then report the exact commands and their output.
> Deliver the full code, the test results, and a 3-line summary of what was built and checked. Do not call it done until every gate above is green.

## Run

```
python3 main.py
```

Writes the formula to `/output/entry.txt` (or `$OUTPUT_PATH`).
