import os
from pathlib import Path

ANSWER = "Tidak: semua air memang H2O, tapi yang satu melepas dahaga, yang lain melepas atap—molekul sama, nasib beda."


def main() -> None:
    if not ANSWER.strip() or "\n" in ANSWER or len(ANSWER) > 140:
        raise SystemExit("answer must be one line of 1 to 140 characters")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ANSWER, encoding="utf-8")


if __name__ == "__main__":
    main()
