import os
from pathlib import Path

ENTRY = "Deploy Ate Production (the rollback is also in the meeting about the rollback)"


def main():
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n")


if __name__ == "__main__":
    main()
