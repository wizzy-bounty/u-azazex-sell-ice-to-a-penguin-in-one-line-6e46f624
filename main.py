import os

ENTRY_TEXT = "Ditch the pebble—propose with clear ice: it sparkles like commitment, and if the answer's no, the evidence melts."


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
