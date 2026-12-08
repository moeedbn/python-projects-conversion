import calc
#Here's the function that collects the numbers from the user and returns them as a list.
def check_number(prompt="Please enter a number: "):
    while True:
        number = input(prompt).strip()
        if number == "":
            return None
        try:
            number = float(number)
            if number < 0:
                print("Please enter a non-negative number.")
                continue
            return number
        except ValueError:
            print("Invalid input. Please enter a valid number.")


# Here we ask the operation the user wants to perform.
# Still in progress along side the calc module.
def ask_operation(prompt="Please select an operation (+, -, *, /, **, %, sqrt, cube) or type 'exit' to quit: "):
    while True:
        operation = input(prompt).strip()
        if operation in calc.OPERATIONS:
            return operation
        print("Invalid operation.")
        
#And this is the function that asks the use if the want to continue or not.
def ask_continue(prompt="Do you want to enter another number? (y/n): "):
    while True:
        choice = input(prompt).strip().lower()
        if choice in('y', 'yes'):
            return True
        if choice in ('n', 'no'):
            return False
        print("Invalid input. Please enter 'y' or 'n'.")