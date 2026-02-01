

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def main():
    print("Simple Calculator")
    print("1. Add")
    print("2. Subtract")

    choice = input("Choose an option (1 or 2): ")

    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    if choice == "1":
        result = add(num1, num2)
        print("Result:", result)
    elif choice == "2":
        result = subtract(num1, num2)
        print("Result:", result)
    else:
        print("Invalid choice")

if __name__ == "__main__":
    main()
