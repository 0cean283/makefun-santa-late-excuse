import os

# Santa's late delivery excuse: one line.
LINE = "Sorry I'm late — the reindeer unionized, and Dasher demanded weekends, dental, and a much bigger sleigh."
assert "\n" not in LINE and len(LINE) <= 200, len(LINE)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
