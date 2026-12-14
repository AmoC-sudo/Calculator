def calculate(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "/":
        if b != 0:
            return a / b
        else:
            return "Division by zero"
    elif operator == "*":
        return a * b
    else:
        return None

def main():
    print("Calculator...")
    print("My first project on github...")
    while True:
        try:
            a = float(input("a = "))
            operator = input("+ - / *: ")
            b = float(input("b = "))
        except ValueError:
            print("Please Enter a valid number!")
            return

        result = calculate(a, b, operator)
        if result is None:
            print("Invalid operation!")
        elif result == "Division by zero":
            print("Division by zero!")
        else:
            print("Result =", result)
            
        
        choice = input("Do you want to continue? y/n")
        choice = choice.lower()
        if choice == "n":
            break

if __name__ == "__main__":
    main()