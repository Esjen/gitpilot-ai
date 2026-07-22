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
    """
    Parses a simple arithmetic expression of the form "number operator number"
    and returns the result.
    """
    parts = expression.split()
    if len(parts) != 3:
        raise ValueError("Invalid expression format. Use 'a op b'")
    
    try:
        num1 = float(parts[0])
        operator = parts[1]
        num2 = float(parts[2])
    except ValueError:
        raise ValueError("Invalid numbers in expression.")

    if operator == '+':
        return add(num1, num2)
    elif operator == '-':
        return subtract(num1, num2)
    elif operator == '*':
        return multiply(num1, num2)
    elif operator == '/':
        return divide(num1, num2)
    elif operator == '^':
        return power(num1, num2)
    else:
        raise ValueError(f"Unsupported operator: {operator}")

if __name__ == "__main__":
    print("Simple Command-Line Calculator")
    print("Supported operators: +, -, *, /, ^")
    print("Enter expressions like '5 + 3' or '2 ^ 3'. Type 'quit' to exit.")

    while True:
        try:
            user_input = input("\nEnter expression: ")
            if user_input.lower() == 'quit':
                break
            result = calculate(user_input)
            print(f"Result: {result}")
        except ValueError as e:
            print(f"Error: {e}")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
