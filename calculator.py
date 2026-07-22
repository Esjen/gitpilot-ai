def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero!")
    return a / b

def power(a, b):
    return a ** b

def calculate(expression):
    parts = expression.split()
    if len(parts) != 3:
        raise ValueError("Invalid expression format. Use 'operand1 operator operand2'")

    try:
        num1 = float(parts[0])
        operator = parts[1]
        num2 = float(parts[2])
    except ValueError:
        raise ValueError("Operands must be valid numbers.")

    if operator == '+':
        return add(num1, num2)
    elif operator == '-':
        return subtract(num1, num2)
    elif operator == '*':
        return multiply(num1, num2)
    elif operator == '/':
        return divide(num1, num2)
    elif operator == '**' or operator == '^':
        return power(num1, num2)
    else:
        raise ValueError(f"Unknown operator: {operator}")

if __name__ == "__main__":
    print("Simple Calculator")
    print("Supported operations: +, -, *, /, **, ^")
    while True:
        try:
            user_input = input("Enter expression (e.g., '2 ** 3') or 'quit': ")
            if user_input.lower() == 'quit':
                break
            result = calculate(user_input)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
