def calculator():
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        op = input("Enter operator (+, -, *, /, %): ")

        if op == '+':
            result = num1 + num2
        elif op == '-':
            result = num1 - num2
        elif op == '*':
            result = num1 * num2
        elif op == '/':
            if num2 != 0:
                result = num1 / num2
            else:
                return "Error: Division by zero!"
        elif op == '%':
            result = num1 % num2
        else:
            return "Invalid operator!"

        return f"Result: {result}"

    except ValueError:
        return "Invalid input! Please enter numbers only."


# Run the calculator
print(calculator())