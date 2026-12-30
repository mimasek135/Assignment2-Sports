from task6 import append_record, match_details

def ask_value():
    while True:
        text = input("Points scored (q to cancel): ").strip()
        if text.lower() == "q":
            return None
        try:
            points = int(text)
        except ValueError:
            print("Enter a whole number, for example 15")
            continue
        if points < 0:
            print("Points cannot be negative")
            continue
        return points


def get_new_record():
    """Collect a match with a valid score or return None if cancelled."""
    points = ask_value()
    if points is None:
        return None
    return match_details(points)


if __name__ == "__main__":
    match = get_new_record()
    if match is None:
        print("Cancelled. No match added.")
    else:
        append_record(match)
        print("Match added")

    if input("Practice points validation? (y/n): ").strip().lower() == "y":
        print("Try ball, then -3, then 0.")
        print("Result:", ask_value())
        print("Try 15.")
        print("Result:", ask_value())
        print("Try q to cancel.")
        print("Result:", ask_value())
