import os

ENTRY = (
    "I'm at 3%: I leave my photos to the cloud, my secrets to your ex, "
    "and my last words to whoever finds a charger."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    with open(path, "r", encoding="utf-8") as handle:
        written = handle.read()
    assert written == ENTRY + "\n"
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    print(f"wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
