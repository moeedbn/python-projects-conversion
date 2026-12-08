
# Checks the number of arguments provided.
def check_numbers(numbers, expected=None):
    if expected is not None and len(numbers) != expected:
        raise ValueError(f"This operation requires {expected} number(s).")

    if len(numbers) == 0:
        raise ValueError("Please provide at least one number.")

    return list(numbers)
