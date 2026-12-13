"""Calculate simple interest from principal, annual rate, and time in years."""

import math


def calculate_simple_interest(principal, rate, time):
    """Return interest using an annual percentage rate and time in years."""
    return principal * (rate / 100) * time


def main():
    print("Simple Interest Calculator")
    try:
        principal = float(input("Enter principal amount: "))
        rate = float(input("Enter annual interest rate (%): "))
        time = float(input("Enter time in years: "))

        if any(not math.isfinite(value) or value < 0
               for value in (principal, rate, time)):
            print("Please enter finite, non-negative numbers.")
            return

        interest = calculate_simple_interest(principal, rate, time)
        total = principal + interest
        if not math.isfinite(interest) or not math.isfinite(total):
            print("The values are too large. Please use smaller numbers.")
            return

        print(f"Simple interest: {interest:.2f}")
        print(f"Total amount: {total:.2f}")
    except ValueError:
        print("Invalid input. Please enter numbers only.")


if __name__ == "__main__":
    main()
