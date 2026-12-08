"""One-Shot TypeScript Prompt Formula.

Prints the paste-ready prompt formula and writes it to /output/entry.txt
(the artifact the make.fun judge reads). Stdlib only, deterministic.
"""

import os

FORMULA = """You are a senior TypeScript engineer. Build {{APP}} with {{STACK}}: {{FEATURES}}.

Rules — non-negotiable:
1. strict + noUncheckedIndexedAccess. No any, as, @ts-ignore, or non-null assertion; model every unknown with a named type or discriminated union.
2. Every failure is a typed Result<T, AppError>; never throw across a boundary, never swallow an error in an empty catch.
3. Pure domain logic, thin I/O shell; every branch and error path has a test.
4. No new dependency without a one-line justification.
5. Ship only files the app needs — no dead code, no TODOs. Legacy code: ratchet — no new violations; the count only falls.

Verify before you call it shipped — run {{COMMANDS}} (typecheck, lint, test, build). All four must pass; paste each command and its full output as proof. If anything is red, fix it and re-run all four. If a requirement is ambiguous, pick the safest reading, note it in one line, and keep building — never stop to ask."""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"formula must be 1-1000 chars, got {len(text)}"
    print(text)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
