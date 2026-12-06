#!/usr/bin/env python3
"""Zero-dependency summary of espresso_machines.csv and coffee_grinders.csv."""

import csv
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_csv(name: str) -> list[dict[str, str]]:
    with (DATA_DIR / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main() -> None:
    machines = load_csv("espresso_machines.csv")
    grinders = load_csv("coffee_grinders.csv")
    pid_count = sum(1 for m in machines if m.get("pid", "").lower() == "true")
    sd_count = sum(1 for g in grinders if g.get("single_dose", "").lower() == "true")
    citations = sum(int(r["citation_count"]) for r in machines + grinders if r.get("citation_count"))
    print(f"Espresso machines: {len(machines)} (PID: {pid_count})")
    print(f"Coffee grinders:   {len(grinders)} (Single-dose: {sd_count})")
    print(f"Total SKUs:        {len(machines) + len(grinders)}")
    print(f"Total citations:   {citations}")


if __name__ == "__main__":
    main()
