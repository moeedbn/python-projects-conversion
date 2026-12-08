# This is a simple calculator module that provides basic arithmetic operations.
# "This part is still isn't in use and ill later add it to the main program"

# This function multiplies two numbers.
def multiply(a, b):
    return a * b

# This function divides two numbers, raising an error if the divisor is zero.
def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b
# This function adds two numbers.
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
#Validates inputs and performs the selected operation.
def calculate(a, b, op):
    if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise ValueError("Both a and b must be numbers.")
    if op in OPERATIONS:
        return OPERATIONS[op](a, b)
    else:
        raise ValueError("Invalid operation.")