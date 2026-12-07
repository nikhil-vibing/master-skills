#!/usr/bin/env python3
"""Generate correct calendar grids for any year, so dates are never hand-typed.

Usage:
  python calendar_grid.py 2027                 # Monday-start, text preview
  python calendar_grid.py 2027 --sunday        # Sunday-start
  python calendar_grid.py 2027 --json out.json # machine-readable grid for layout tools

JSON shape: {"year", "week_start", "weekday_labels", "is_leap",
             "jan1_weekday", "months": [{"month", "name", "weeks": [[day|null x7] ...]}]}
Every month is padded to 6 weeks so all sheets share one grid height.
"""
import argparse
import calendar
import datetime
import json


def build(year: int, sunday: bool):
    first = calendar.SUNDAY if sunday else calendar.MONDAY
    cal = calendar.Calendar(firstweekday=first)
    labels = ["S", "M", "T", "W", "T", "F", "S"] if sunday else ["M", "T", "W", "T", "F", "S", "S"]
    months = []
    for m in range(1, 13):
        weeks = [[d or None for d in w] for w in cal.monthdayscalendar(year, m)]
        while len(weeks) < 6:
            weeks.append([None] * 7)
        months.append({"month": m, "name": calendar.month_name[m], "weeks": weeks})
    return {
        "year": year,
        "week_start": "Sunday" if sunday else "Monday",
        "weekday_labels": labels,
        "is_leap": calendar.isleap(year),
        "jan1_weekday": datetime.date(year, 1, 1).strftime("%A"),
        "months": months,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("year", type=int)
    p.add_argument("--sunday", action="store_true", help="Sunday-start weeks")
    p.add_argument("--json", metavar="PATH", help="write JSON grid to PATH")
    a = p.parse_args()
    data = build(a.year, a.sunday)
    if a.json:
        with open(a.json, "w") as f:
            json.dump(data, f, indent=1)
        print(f"Wrote {a.json}")
    print(f"{a.year}: 1 Jan is a {data['jan1_weekday']}; leap year: {data['is_leap']}; week starts {data['week_start']}")
    for mo in data["months"]:
        print(f"\n{mo['name']}")
        print(" ".join(f"{l:>2}" for l in data["weekday_labels"]))
        for w in mo["weeks"]:
            if any(w):
                print(" ".join(f"{d:>2}" if d else "  " for d in w))


if __name__ == "__main__":
    main()
