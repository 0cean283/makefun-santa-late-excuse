import os

# Santa explaining a late delivery in one line.
LINE = "Sorry, the reindeer unionized mid-route and demanded cocoa breaks every rooftop."
assert len(LINE) <= 200, "line too long"

def write_entry():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")

if __name__ == "__main__":
    write_entry()
