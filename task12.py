import json

from task6 import append_record
from task7 import get_new_record
from task8 import calculate_average


def load_records(filename):
    """Load saved matches or return an empty list if the file is missing."""
    try:
        with open(filename, "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def save_records(filename, records):
    """Save the match list to a JSON file."""
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=4, ensure_ascii=False)


def calculate_summary(records):
    """Calculate scoring statistics for a nonempty list."""
    if not records:
        return None

    points = [match["value"] for match in records]
    total = sum(points)
    return {
        "count": len(points),
        "total": total,
        "average": calculate_average(total, len(points)),
        "min": min(points),
        "max": max(points)
    }


def show_summary(summary):
    """Display the sports summary or an empty dataset message."""
    if summary is None:
        print("No records available")
        return

    print("Sports Match Summary")
    print("Match appearances:", summary["count"])
    print("Total points:", summary["total"])
    print(f"Average points: {summary['average']:.2f}")
    print("Minimum points:", summary["min"])
    print("Maximum points:", summary["max"])


def main():
    """Load matches, optionally add one, and display the current summary."""
    records = load_records("records.json")
    match = get_new_record()

    if match is None:
        print("Cancelled. No match added.")
    else:
        records.append(match)
        save_records("records.json", records)
        append_record(match)
        print("Match saved")

    show_summary(calculate_summary(records))


if __name__ == "__main__":
    main()
    print("\nMissing file example")
    show_summary(calculate_summary(load_records("missing_matches.json")))
