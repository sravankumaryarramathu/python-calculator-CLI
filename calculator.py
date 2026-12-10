# Addition
def addition(a, b):
    return a + b

# Subtraction
def subtraction(a, b):
    return a - b

# Multiplication
def multiplication(a, b):
    return a * b

# Division
def division(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b


# Main calculator program
while True:

    print("\n----- Python Calculator -----")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("Thank you for using Calculator!")
        break

    if choice not in ["1", "2", "3", "4"]:
        print("Invalid choice. Please try again.")
        continue

    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))

    if choice == "1":
        print("Result:", addition(a, b))

    elif choice == "2":
        print("Result:", subtraction(a, b))

    elif choice == "3":
        print("Result:", multiplication(a, b))

    elif choice == "4":
        print("Result:", division(a, b))