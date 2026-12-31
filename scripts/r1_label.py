"""Label the Pilot pairs one at a time, timing each. Resumes at the first unlabeled row.

    .venv/bin/python scripts/r1_label.py                             # data/labels/r1_pilot.csv
    .venv/bin/python scripts/r1_label.py data/labels/r1_relabel.csv
"""
import csv
import os
import sys
import time
from pathlib import Path

# Key order matches docs/pilot/codebook.md, sections 3 and 4.
CATEGORIES = {
    "1": "Deleted-Admin",
    "2": "Deleted-User",
    "3": "Off-target",
    "4": "Target-induced",
    "5": "Correction",
    "6": "Unspecified",
}
MENU = "  ".join(f"{key} {name}" for key, name in CATEGORIES.items())


def load(path: Path) -> tuple[list[str], list[dict]]:
    with open(path, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader.fieldnames), list(reader)


def save(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    # Write a full copy, then swap it in, so a crash mid-write can't damage existing labels.
    temp = path.with_suffix(".tmp")
    with open(temp, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
    os.replace(temp, path)


def ask_label() -> str | None:
    while True:
        key = input(f"\n{MENU}  q quit\n> ").strip().lower()
        if key == "q":
            return None
        if key in CATEGORIES:
            return CATEGORIES[key]
        print("Type 1-6 or q, then Enter.")


def label_rows(path: Path) -> None:
    fieldnames, rows = load(path)
    for number, row in enumerate(rows, start=1):
        if row["label"]:
            continue
        print("\033[2J\033[H", end="")
        print(f"[{number}/{len(rows)}]  {row['snope_id']}")
        print(f"\n===== TARGET =====\n{row['target_text']}")
        print(f"\n===== SNOPE =====\n{row['snope_text']}")

        start = time.monotonic()
        label = ask_label()
        seconds = time.monotonic() - start
        if label is None:
            break
        note = input(f"{label}. Note (Enter for none): ").strip()

        row.update(label=label, seconds=f"{seconds:.1f}", notes=note)
        save(path, fieldnames, rows)

    done = sum(bool(row["label"]) for row in rows)
    print(f"\n{done} of {len(rows)} labeled in {path}")


if __name__ == "__main__":
    csv_path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data/labels/r1_pilot.csv")
    try:
        label_rows(csv_path)
    except (KeyboardInterrupt, EOFError):
        print("\nStopped. The item on screen was not saved; everything before it was.")
