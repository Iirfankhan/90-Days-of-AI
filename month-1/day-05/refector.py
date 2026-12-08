def get_grade(marks):
    """Return the grade for the given marks."""
    if marks < 0 or marks > 100:
        return "Invalid marks"
    elif marks >= 80:
        return "A"
    elif marks >= 65:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "F"


def km_to_miles(km):
    """Return the miles for a distance in kilometres."""
    return km * 0.621371


def split_bill(bill, tip_percent, people):
    """Return the tip, the total and each person's share."""
    tip = bill * tip_percent / 100
    total = bill + tip
    share = total / people
    return tip, total, share


if __name__ == "__main__":
    marks = float(input("Enter marks: "))
    print(f"Grade: {get_grade(marks)}")

    km = float(input("Enter kilometres: "))
    print(f"{km} km = {km_to_miles(km):.2f} miles")

    bill = float(input("Bill: "))
    tip_percent = float(input("Tip %: "))
    people = int(input("People: "))
    tip, total, share = split_bill(bill, tip_percent, people)
    print(f"Tip: {tip:.2f}")
    print(f"Total: {total:.2f}")
    print(f"Each person pays: {share:.2f}")