
# This module provides basic arithmetic operations.

def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def power(a, b):
    return a ** b


def modulus(a, b):
    if b == 0:
        raise ValueError("Cannot perform modulus with zero.")
    return a % b


def square_root(a):
    if a < 0:
        raise ValueError("Cannot calculate square root of a negative number.")
    return a ** 0.5


def cube(number):
    return number * number * number


OPERATIONS = {
    '+': add,
    '-': subtract,
    '*': multiply,
    '/': divide,
    '**': power,
    '%': modulus,
    'sqrt': square_root,
    'cube': cube
}


# Validates inputs and performs the selected operation.
def calculate(a, b, op):
    if op not in OPERATIONS:
        raise ValueError("Invalid operation.")

    if not isinstance(a, (int, float)):
        raise ValueError("The first value must be a number.")

    if op in ('sqrt', 'cube'):
        return OPERATIONS[op](a)

    if not isinstance(b, (int, float)):
        raise ValueError("The second value must be a number.")

    return OPERATIONS[op](a, b)
