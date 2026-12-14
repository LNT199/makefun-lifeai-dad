import os
from pathlib import Path

ENTRY = "I asked my AI to remind me to call Dad; it now calls him itself every Sunday, and he asks it how I'm doing."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = Path(output_dir) / "entry.txt"
    else:
        out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
