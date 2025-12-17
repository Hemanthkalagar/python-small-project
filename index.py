def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: Division by zero"

while True:
    print("\n--- Menu ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 5:
        print("Exiting program")
        break

    a = int(input("Enter first number: "))
    b = int(input("Enter second number: "))

    if choice == 1:
        print("Output =", add(a, b))
    elif choice == 2:
        print("Output =", sub(a, b))
    elif choice == 3:
        print("Output =", multiply(a, b))
    elif choice == 4:
        print("Output =", divide(a, b))
    else:
        print("Invalid choice")