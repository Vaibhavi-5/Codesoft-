def simple_calculator():
    print("=== Simple Calculator ===")
    
    while True:
        try:
            num1 = float(input("Enter the first number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            
    operator = input("Choose an operation (+, -, *, /): ").strip()
    
    while True:
        try:
            num2 = float(input("Enter the second number: "))
            break
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            
    if operator == '+':
        result = num1 + num2
        print(f"\nResult: {num1} + {num2} = {result}")
    elif operator == '-':
        result = num1 - num2
        print(f"\nResult: {num1} - {num2} = {result}")
    elif operator == '*':
        result = num1 * num2
        print(f"\nResult: {num1} * {num2} = {result}")
    elif operator == '/':
        if num2 == 0:
            print("\nError: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print(f"\nResult: {num1} / {num2} = {result}")
    else:
        print(f"\nError: '{operator}' is an invalid operator.")

if __name__ == "__main__":
    simple_calculator()