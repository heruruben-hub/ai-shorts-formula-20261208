# SPDX-License-Identifier: MIT
"""Write the AI Shorts formula entry text to /output/entry.txt."""

import os

ENTRY = (
    "HOOK0-2s:06:00 alarm+wallet moved,'AI farmed,I slept—1 move broke',"
    "hide balance.CAP word-by-word,bold white low-3rd,yellow nums/verbs."
    "BEATS02:00 claim→03:30 swap→05:00 fail=re-hook→06:00 balance+tmrw? loop."
    "CapCut cap42pt+stroke,TTS1.1x,zoom-cut/2s.Lock hook/cap/beats;swap task."
)


def validate(text: str) -> str:
    """Enforce the entry gate: 1-280 characters, not only whitespace."""
    if not text.strip():
        raise ValueError("entry text must not be empty or only whitespace")
    if len(text) > 280:
        raise ValueError(f"entry text is {len(text)} characters; limit is 280")
    return text


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
