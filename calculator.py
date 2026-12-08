# TASK 2: SIMPLE CALCULATOR

print("========== SIMPLE CALCULATOR ==========")

try:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("\nSelect an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Enter your choice (1-4): ").strip()

    if choice == "1":
        print("Result =", num1 + num2)
    elif choice == "2":
        print("Result =", num1 - num2)
    elif choice == "3":
        print("Result =", num1 * num2)
    elif choice == "4":
        if num2 == 0:
            print("Error: Division by zero is not allowed.")
        else:
            print("Result =", num1 / num2)
    else:
        print("Invalid choice. Please select 1 to 4.")

except ValueError:
    print("Invalid input. Please enter numbers only.")

print("Thank you for using Simple Calculator!")
