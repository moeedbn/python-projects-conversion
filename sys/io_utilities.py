
# Converts terminal arguments into numbers.
def check_numbers(arguments):
    numbers = []

    for argument in arguments:
        try:
            number = float(argument)
            numbers.append(number)

        except ValueError:
            raise ValueError(f"Invalid number: {argument}")

    return numbers
