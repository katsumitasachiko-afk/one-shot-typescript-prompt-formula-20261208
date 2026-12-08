import os
from pathlib import Path


ENTRY = """ROLE: Senior TypeScript staff engineer. Build [APP] for [USER]: [PROBLEM] on [STACK], acceptance=[ACCEPTANCE]. Restate I/O, edges, assumptions; plan, code, verify once.

RULES: strict + noUncheckedIndexedAccess + exactOptionalPropertyTypes. NO ESCAPE HATCHES: ban any, unsafe casts, non-null !, @ts-ignore/@ts-expect-error. Parse unknown at boundaries; use discriminated unions/Result<T,E> and typed errors. Pure domain, adapter I/O; handle every failure/rejection. No swallowed errors, secret/PII logs, scope creep. Test each criterion plus happy, empty, malformed, failure paths.

GATE (NON-NEGOTIABLE): npm run typecheck; npm run lint -- --max-warnings=0; npm test -- --coverage; npm run build; [SMOKE]. All exit 0, warnings=0, coverage >= [COVERAGE]. Fix root causes and rerun; never weaken gates. SHIP only after.

PROOF: paste real outputs; list files, coverage, smoke, assumptions, risks; TODOs=none. VARIANTS: API auth/validation; UI loading/empty/error/a11y; CLI help/exit codes."""


def main() -> None:
    script_dir = Path(__file__).resolve().parent
    output_dir = Path(script_dir.anchor) / "output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
