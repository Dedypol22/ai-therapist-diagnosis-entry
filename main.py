"""Your AI Therapist's Diagnosis entry for make.fun competition
u-motasimfuad-your-ai-therapist-s-diagnosis-4be14a41.

Writes exactly one line — the funniest single-line diagnosis an AI
therapist hands its human — to entry.txt, nothing else.
"""

import os

LINE = (
    "Diagnosis: compulsive apology disorder. "
    "You said sorry twelve times in this session, "
    "including once to the chair."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(output_dir, "entry.txt")
    os.makedirs(output_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == LINE, "entry.txt does not match LINE exactly"
    assert 1 <= len(written) <= 200, "entry.txt must be 1-200 characters"
    assert "\n" not in written, "entry.txt must be a single line"
    assert written.strip(), "entry.txt must not be only whitespace"
    # No leading/trailing whitespace: the judge reads the line exactly as
    # submitted, and a stray space would blunt the clean delivery.
    assert written == written.strip(), "entry.txt must have no edge whitespace"
    print(LINE)


if __name__ == "__main__":
    main()
