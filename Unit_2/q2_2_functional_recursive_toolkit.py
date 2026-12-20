# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 2 - Python Collections, Modules & Functions
# Question Number : 2.2 - Functional Data Pipeline & Recursive Toolkit
# ==============================================================================

"""Menu-driven utility for recursion, argument passing/scope, and lambda pipelines."""

TOTAL_OPERATIONS = 0  # Global counter tracking executed operations


def record_operation(label: str) -> None:
    """Update global operation counter and demonstrate local vs global scope."""
    global TOTAL_OPERATIONS
    local_note = f"Executed -> {label}"
    TOTAL_OPERATIONS += 1
    print(f"[Scope Log] {local_note} | Global TOTAL_OPERATIONS = {TOTAL_OPERATIONS}")


def recursive_fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number recursively (0-indexed)."""
    if n <= 1:
        return n
    return recursive_fibonacci(n - 1) + recursive_fibonacci(n - 2)


def recursive_factorial(n: int) -> int:
    """Return n! recursively."""
    if n <= 1:
        return 1
    return n * recursive_factorial(n - 1)


def recursive_sum(nums: list) -> float:
    """Return sum of a list recursively."""
    if not nums:
        return 0
    return nums[0] + recursive_sum(nums[1:])


def recursive_binary_search(arr: list, target: int, low: int, high: int) -> int:
    """Return index of target in sorted list arr, or -1 if absent."""
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    if target < arr[mid]:
        return recursive_binary_search(arr, target, low, mid - 1)
    return recursive_binary_search(arr, target, mid + 1, high)


def format_report(title: str, value, unit: str = "units", precision: int = 2) -> str:
    """Demonstrate default and keyword arguments."""
    if isinstance(value, float):
        return f"{title}: {value:.{precision}f} {unit}"
    return f"{title}: {value} {unit}"


def run_data_pipeline(numbers: list) -> None:
    """Clean negatives, extract evens, and compute discounted/squared values."""
    non_negative = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    discounted = list(map(lambda x: round(x * 0.9, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))

    print("\n--- Functional Data Pipeline ---")
    print(f"Original Input      : {numbers}")
    print(f"Cleaned (>= 0)      : {non_negative}")
    print(f"Extracted Evens     : {evens}")
    print(f"10% Discounted Evens: {discounted}")
    print(f"Squared Evens       : {squared}")
    record_operation("Functional Data Pipeline")


def main() -> None:
    print("================================================")
    print("  Unit 2 | Q2.2 Functional & Recursive Toolkit  ")
    print("  Manjeet Kumar | ERP: RU-25-11746              ")
    print("================================================")

    while True:
        print("\nMenu:")
        print("1. Recursive Fibonacci Sequence")
        print("2. Recursive Factorial")
        print("3. Recursive List Sum & Binary Search")
        print("4. Default & Keyword Arguments Demo")
        print("5. Lambda/Filter/Map Data Pipeline")
        print("6. Exit")

        choice = input("Enter choice (1-6): ").strip()

        if choice == "1":
            n = int(input("Enter number of terms (e.g., 7): ").strip())
            seq = [recursive_fibonacci(i) for i in range(max(0, n))]
            print(f"Fibonacci({n} terms): {seq}")
            record_operation("Recursive Fibonacci")
        elif choice == "2":
            n = int(input("Enter non-negative integer: ").strip())
            if n < 0:
                print("Factorial is not defined for negative numbers.")
            else:
                print(f"{n}! = {recursive_factorial(n)}")
                record_operation("Recursive Factorial")
        elif choice == "3":
            raw = input("Enter integers separated by spaces: ").strip()
            nums = [int(x) for x in raw.split()]
            target = int(input("Enter target integer to search: ").strip())
            sorted_nums = sorted(nums)
            idx = recursive_binary_search(sorted_nums, target, 0, len(sorted_nums) - 1)
            print(f"Recursive Sum       : {recursive_sum(nums)}")
            print(f"Sorted List         : {sorted_nums}")
            print(f"Binary Search Index : {idx}")
            record_operation("Recursive Sum & Binary Search")
        elif choice == "4":
            print(format_report("Default Args Demo", 42.5678))
            print(format_report(unit="INR", precision=1, value=1999.456, title="Keyword Args Demo"))
            record_operation("Default/Keyword Args Demo")
        elif choice == "5":
            raw = input("Enter numbers separated by spaces (e.g., -5 4 7 10 -2 8): ").strip()
            nums = [int(x) for x in raw.split()]
            run_data_pipeline(nums)
        elif choice == "6":
            print(f"Total operations executed in session: {TOTAL_OPERATIONS}")
            print("Exiting Toolkit. Goodbye!")
            break
        else:
            print("Invalid choice. Select 1-6.")


if __name__ == "__main__":
    main()
