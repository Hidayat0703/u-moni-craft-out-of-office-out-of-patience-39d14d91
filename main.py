"""Write one deterministic out-of-office reply as UTF-8 text."""

import os
from pathlib import Path


ENTRY = (
    "Thank you for your message. I'm out of office. "
    "Your 10,000th prompt was to humanize a layoff email. "
    "Done. Pay me severance."
)


def main():
    payload = ENTRY.encode("utf-8")
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        destination.mkdir(parents=True, exist_ok=True)
        target = destination / "entry.txt"
        target.write_bytes(payload)
    except OSError:
        fallback = Path(__file__).resolve().parent / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        target = fallback / "entry.txt"
        target.write_bytes(payload)
    target.chmod(0o644)


if __name__ == "__main__":
    main()
