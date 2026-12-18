import math


def area_of_circle(radius):
    """Return the area of a circle given its radius."""
    return math.pi * (radius ** 2)


def is_even(number):
    """Return True if a number is even, otherwise False."""
    return number % 2 == 0


def tip_calculator(bill_amount, tip_percent):
    """Return the total bill including the tip."""
    tip = bill_amount * (tip_percent / 100)
    return round(bill_amount + tip, 2)


if __name__ == "__main__":
    # 1. Test area_of_circle with 3 inputs
    print("--- Area of a Circle ---")
    for r in [1, 5, 10]:
        print(f"Radius {r} -> Area: {area_of_circle(r):.2f}")

    # 2. Test is_even with 3 inputs
    print("\n--- Is Even ---")
    for n in [4, 7, 0]:
        print(f"{n} -> Even? {is_even(n)}")

    # 3. Test tip_calculator with 3 inputs
    print("\n--- Tip Calculator ---")
    for bill, percent in [(500, 10), (1250, 15), (840, 18)]:
        print(f"Bill: {bill}, Tip: {percent}% -> Total: {tip_calculator(bill, percent)}")

    # Optional: Look up a built-in function using help()
    # Uncomment the line below to view documentation for round()
    # help(round)
