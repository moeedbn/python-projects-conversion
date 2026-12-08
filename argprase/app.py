
import argparse
import calc
import io_utilities
import design


def main():
    design.show_welcome()

    parser = argparse.ArgumentParser(
        description="Number Collector and Calculator"
    )

    parser.add_argument("operation", help="Select an operation")
    parser.add_argument("numbers", nargs="*", type=float,
                        help="Enter the numbers")

    args = parser.parse_args()

    try:
        if args.operation == "collect":
            numbers = io_utilities.check_numbers(args.numbers)
            print("You have entered the following numbers:", numbers)
            return

        if args.operation in ("sqrt", "cube"):
            numbers = io_utilities.check_numbers(args.numbers, 1)
            result = calc.calculate(numbers[0], None, args.operation)

        else:
            numbers = io_utilities.check_numbers(args.numbers, 2)
            result = calc.calculate(numbers[0], numbers[1], args.operation)

        print(f"Result: {result}")

    except ValueError as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
