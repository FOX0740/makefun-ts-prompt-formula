#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula to /output/entry.txt.
"""
import os

ENTRY = (
    "You are a senior TypeScript engineer. Build {APP} for {AUDIENCE} "
    "to achieve {GOAL}. Stack: TypeScript strict mode, {FRAMEWORK}, {RUNTIME}.\n"
    "Rules: strict mode on; no `any`, no `as any`, no ts-ignore, no non-null "
    "assertions; type every function and every boundary; validate all external "
    "input at the edge and reject bad input with a clear error; handle every "
    "error explicitly - no empty catches, no swallowed rejections; no TODOs, "
    "stubs, or placeholder code.\n"
    "Structure: small pure modules, one concern per file, named exports only.\n"
    "Tests: unit tests for every public function plus edge cases; run "
    "`npm test`, `npm run build`, `npm run lint` - all must pass with zero "
    "errors and zero warnings.\n"
    "Verify before shipping: run the app end to end, exercise the happy path "
    "and one failure path, then report the exact commands and their output.\n"
    "Deliver the full code, the test results, and a 3-line summary of what was "
    "built and checked. Do not call it done until every gate above is green."
)

MIN_LEN = 1
MAX_LEN = 1000


def main() -> None:
    text = ENTRY
    assert MIN_LEN <= len(text) <= MAX_LEN, f"entry length {len(text)} outside gate"
    assert text.strip(), "entry must not be only whitespace"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Read-back verification: confirm what was written is exactly the entry
    # and still within the gate.
    with open(out_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written entry differs from ENTRY"
    assert MIN_LEN <= len(written) <= MAX_LEN, "written length outside gate"
    # Reusability check: the formula must stay project-agnostic via placeholders.
    for placeholder in ("{APP}", "{AUDIENCE}", "{GOAL}", "{FRAMEWORK}", "{RUNTIME}"):
        assert placeholder in written, f"missing placeholder {placeholder}"
    print(f"[ok] entry written: {len(written)} chars (gate {MIN_LEN}-{MAX_LEN})")
    print(text)


if __name__ == "__main__":
    main()
