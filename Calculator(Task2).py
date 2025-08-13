# Task 2 - Calculator

while True:
    print("\n**** Welcome to Calculator ****")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")
    
    choice = int(input("Enter your choice (1-5): "))

    if choice in [1, 2, 3, 4]:
        a = float(input("Enter the first number: "))
        b = float(input("Enter the second number: "))

        if choice == 1:
            print("Result:", a + b)
        elif choice == 2:
            print("Result:", a - b)
        elif choice == 3:
            print("Result:", a * b)
        elif choice == 4:
            if b != 0:
                print("Result:", a / b)
            else:
                print("Error: Division by zero is not allowed.")
    elif choice == 5:
        print("Exiting calculator...")
        break
    else:
        print("Invalid choice. Please try again.")
