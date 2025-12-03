# Implement a Simple Calculator Using if-elif-else Statements
while True:
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))

    print("Select operation:")
    print("1. Addition ")
    print("2. Subtraction ")
    print("3. Multiplication")
    print("4. Division ")

    choice = input("Enter choice: ")
    
    if choice == "1":
        print("Result:", num1 + num2)
    elif choice =="2":
        print("Result:", num1 - num2)
    elif choice =="3":
        print("Result:", num1 * num2)
    elif choice =="4":
        if num2 != 0:
            print("Result:", num1 / num2)
        else:
            print("Error! Division by zero not allowed.")
    elif choice == "5":
        print("Exiting the calculator... Goodbye!")
        break
    else:
        print("Invalid input")

