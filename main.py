"""One-line toaster excuse entry for make.fun."""
import os

LINE = "You left my crumb tray full since March, set me to 7 for a frozen bagel, then acted shocked when I finally filed my resignation in smoke."
CAP = 160


def write_entry():
    target = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")

if __name__ == "__main__":
    assert len(LINE) == 137, len(LINE)
    assert len(LINE) <= CAP, len(LINE)
    write_entry()
    print(LINE)
