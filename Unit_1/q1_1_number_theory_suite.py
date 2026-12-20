# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 1 - Python Fundamentals, Strings & Tuples
# Question Number : 1.1 - Menu-Driven Number Theory & Pattern Suite
# ==============================================================================

"""Menu-driven console program for number theory operations and numeric patterns."""


def get_positive_int(prompt: str) -> int:
    """Prompt until the user enters a valid positive integer using explicit casting."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("Invalid input. Please enter an integer.")
            continue
        if value <= 0:
            print("Please enter a positive integer (> 0).")
            continue
        return value


def prime_check_and_factors(num: int) -> None:
    """Check if a number is prime and print its prime factorization."""
    if num == 1:
        print("1 is neither prime nor composite. Prime factors: []")
        return

    factors = []
    temp = num
    divisor = 2
    while divisor * divisor <= temp:
        while temp % divisor == 0:
            factors.append(divisor)
            temp //= divisor
        divisor += 1
    if temp > 1:
        factors.append(temp)

    is_prime = len(factors) == 1 and factors[0] == num
    print(f"Number       : {num}")
    print(f"Is Prime     : {'Yes' if is_prime else 'No'}")
    print(f"Prime Factors: {' x '.join(str(f) for f in factors)}")


def armstrong_and_palindrome(num: int) -> None:
    """Verify whether a number is an Armstrong number and/or a Palindrome."""
    digits = str(num)
    power = len(digits)
    armstrong_sum = sum(int(d) ** power for d in digits)
    is_armstrong = armstrong_sum == num

    reversed_num = 0
    temp = num
    while temp > 0:
        reversed_num = reversed_num * 10 + (temp % 10)
        temp //= 10
    is_palindrome = reversed_num == num

    print(f"Number       : {num}")
    print(f"Armstrong    : {'Yes' if is_armstrong else 'No'} (sum of {power}-th powers = {armstrong_sum})")
    print(f"Palindrome   : {'Yes' if is_palindrome else 'No'} (reversed = {reversed_num})")


def gcd_and_lcm(a: int, b: int) -> None:
    """Compute GCD (Euclidean algorithm) and LCM using arithmetic operators."""
    x, y = a, b
    while y != 0:
        x, y = y, x % y
    gcd_val = x
    lcm_val = (a * b) // gcd_val
    print(f"Numbers: {a}, {b}")
    print(f"GCD    : {gcd_val}")
    print(f"LCM    : {lcm_val}")


def numeric_pyramid(rows: int) -> None:
    """Print a centered numeric pyramid pattern using nested for-loops."""
    print(f"\nNumeric Pyramid ({rows} rows):")
    for i in range(1, rows + 1):
        print("  " * (rows - i), end="")
        for j in range(1, i + 1):
            print(f"{j} ", end="")
        for j in range(i - 1, 0, -1):
            print(f"{j} ", end="")
        print()


def main() -> None:
    print("==========================================")
    print("  Unit 1 | Q1.1 Number Theory & Patterns  ")
    print("  Manjeet Kumar | ERP: RU-25-11746        ")
    print("==========================================")

    while True:
        print("\nMenu:")
        print("1. Prime Check & Prime Factors")
        print("2. Armstrong & Palindrome Verification")
        print("3. GCD & LCM Calculation")
        print("4. Numeric Pyramid Pattern")
        print("5. Future Feature (Placeholder)")
        print("6. Exit")

        choice_raw = input("Enter your choice (1-6): ").strip()
        try:
            choice = int(choice_raw)
        except ValueError:
            print("Invalid choice type. Please enter a number between 1 and 6.")
            continue

        if choice < 1 or choice > 6:
            print("Choice out of range. Please select 1 to 6.")
            continue

        if choice == 1:
            n = get_positive_int("Enter a positive integer: ")
            prime_check_and_factors(n)
        elif choice == 2:
            n = get_positive_int("Enter a positive integer: ")
            armstrong_and_palindrome(n)
        elif choice == 3:
            a = get_positive_int("Enter first positive integer: ")
            b = get_positive_int("Enter second positive integer: ")
            gcd_and_lcm(a, b)
        elif choice == 4:
            rows = get_positive_int("Enter number of rows (1-15): ")
            numeric_pyramid(min(rows, 15))
        elif choice == 5:
            # Placeholder for a future extension
            pass
            print("Option 5 is reserved for a future feature.")
        else:
            print("Exiting Number Theory Suite. Goodbye!")
            break


if __name__ == "__main__":
    main()
