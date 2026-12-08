
import sys
import io_utilities
import calc
import design


def main():
    design.show_welcome()

    if len(sys.argv) < 2:
        print("Please provide an operation.")
        return

    operation = sys.argv[1]

    try:
        if operation == "collect":
            numbers = io_utilities.check_numbers(sys.argv[2:])
            print("You have entered the following numbers:", numbers)
            return

        if operation in ("sqrt", "cube"):
            if len(sys.argv) != 3:
                raise ValueError("This operation requires one number.")

            numbers = io_utilities.check_numbers(sys.argv[2:])
            result = calc.calculate(numbers[0], None, operation)

        else:
            if len(sys.argv) != 4:
                raise ValueError("This operation requires two numbers.")

            numbers = io_utilities.check_numbers(sys.argv[2:])
            result = calc.calculate(numbers[0], numbers[1], operation)

        print(f"Result: {result}")

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
