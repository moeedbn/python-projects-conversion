
import typer
import calc
import io_utilities
import design


def main(operation: str, numbers: list[float] = typer.Argument([])):
    design.show_welcome()

    try:
        if operation == "collect":
            numbers = io_utilities.check_numbers(numbers)
            print("You have entered the following numbers:", numbers)
            return

        if operation in ("sqrt", "cube"):
            numbers = io_utilities.check_numbers(numbers, 1)
            result = calc.calculate(numbers[0], None, operation)

        else:
            numbers = io_utilities.check_numbers(numbers, 2)
            result = calc.calculate(numbers[0], numbers[1], operation)

        print(f"Result: {result}")

    except ValueError as e:
        raise typer.BadParameter(str(e))


if __name__ == "__main__":
    typer.run(main)
