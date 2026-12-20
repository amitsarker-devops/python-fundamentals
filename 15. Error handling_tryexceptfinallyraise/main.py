try:
    num1 = int(input("Enter a number: "))
    num2 = int(input("Enter another number: "))
    operation = input("Enter an operation (+, -, *, /): ")
    
    if operation == '+':
        result = num1 + num2
    elif operation == '-':
        result = num1 - num2
    elif operation == '*':
        result = num1 * num2
    elif operation == '/':
        result = num1 / num2
    else:
        raise ValueError("Invalid operation. Please use +, -, *, or /.")
except ValueError as ve:
    print(f"ValueError: {ve}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
    