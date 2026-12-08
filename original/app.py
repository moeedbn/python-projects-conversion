import io_utilities
import calc
import design


#here's the function that collects the numbers from the user and returns them as a list
def collect_answer():
    numbers = []
    while True:
        number = io_utilities.check_number()
        if number is None:
            break
        numbers.append(number)
        choice = input("Do you want to enter another number? (y/n): ")
        if choice.lower() != 'y':
            break
    return numbers



# Here the last events happen as the numbers are called
def main():
    numbers = collect_answer()
    print("-" * 50)
    print("You have entered the following numbers:", numbers)
    print("-" * 50)
    results = []
    while True:
        first_number = io_utilities.check_number("Please enter the first number for the operation: ")
        second_number = io_utilities.check_number("Please enter the second number for the operation: ")
        operation = io_utilities.ask_operation()
        
        try:
            result = calc.calculate(first_number, second_number, operation)
        except (ZeroDivisionError, ValueError, TypeError) as e:
            print(f"Error: {e}")
        else:
            print(f"The result of {first_number} {operation} {second_number} is: {result}")
            results.append(result)
            
        if not io_utilities.ask_continue():
            break 

# And here is the finishing touch of it all
if __name__ == "__main__":
    main()
