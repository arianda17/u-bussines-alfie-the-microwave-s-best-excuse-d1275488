#!/usr/bin/env python3
import os
import sys

def main():
    entry = "I spun the plate for show while the magnetron ghosted — frozen centre, hot rim."
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(entry)

if __name__ == "__main__":
    main()