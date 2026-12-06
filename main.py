"""Write the hot-take competition entry to /output/entry.txt."""

import os
import tempfile

ENTRY = (
    "A test your AI agent wrote that never failed proves nothing: "
    "green on the first run is a guess, not a safety net."
)
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    """Create /output if needed and write ENTRY to /output/entry.txt."""
    assert 1 <= len(ENTRY) <= 199, f"Entry length must be 1-199, got {len(ENTRY)}"

    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        pass

    payload = f"{ENTRY}\n"
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", dir=tempfile.gettempdir(), delete=False
        ) as tmp_file:
            tmp_path = tmp_file.name
            tmp_file.write(payload)
        os.replace(tmp_path, OUTPUT_PATH)
        tmp_path = None
    except OSError:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as out_file:
            out_file.write(payload)
    finally:
        if tmp_path and os.path.exists(tmp_path):
            try:
                os.remove(tmp_path)
            except OSError:
                pass

    print(f"Wrote entry ({len(ENTRY)} chars): {ENTRY}")


if __name__ == "__main__":
    main()
