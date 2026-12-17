# Three-word production outage alert + parenthetical, <=140.
# Form first: exactly three words before the bracket. Angle:
# the cache remembers everything except the one thing needed.
import os

LINE = "Cache Said No (it remembered everything except the password)"

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    head = LINE.split("(")[0].split()
    assert len(head) == 3, head
    assert 1 <= len(LINE) <= 140, len(LINE)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
