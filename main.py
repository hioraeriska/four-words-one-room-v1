import os
from pathlib import Path

ENTRY = 'She set the coffee down in front of the whole open floor and I said: "Thanks, Mom. — Ma\'am. SORRY. Ma\'am."'

out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main():
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

