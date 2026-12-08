
import click
import calc
import io_utilities
import design


@click.command()
@click.argument("operation")
@click.argument("numbers", nargs=-1, type=float)
def main(operation, numbers):
    design.show_welcome()

    try:
        if operation == "collect":
            numbers = io_utilities.check_numbers(numbers)
            click.echo("You have entered the following numbers:")
            click.echo(numbers)
            return

        if operation in ("sqrt", "cube"):
            numbers = io_utilities.check_numbers(numbers, 1)
            result = calc.calculate(numbers[0], None, operation)

        else:
            numbers = io_utilities.check_numbers(numbers, 2)
            result = calc.calculate(numbers[0], numbers[1], operation)

        click.echo(f"Result: {result}")

    except ValueError as e:
        raise click.ClickException(str(e))


if __name__ == "__main__":
    main()
