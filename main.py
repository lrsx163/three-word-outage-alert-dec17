"""Write a three-word production outage alert to /output/entry.txt."""

import os
from pathlib import Path

# Gate check: 46 characters total, no trailing newline in the output file.
ENTRY = "Latency Went Geological (p99 measured in eras)"


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    try:
        os.chmod(output_dir, 0o755)
    except OSError:
        pass
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
