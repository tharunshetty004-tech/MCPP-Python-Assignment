import mymath
while True:
    print("\n===== MATHEMATICAL OPERATIONS =====")
    print("1. Factorial")
    print("2. Check Prime Number")
    print("3. Reverse a Number")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == '4':
        print("Exit the program")
        break

    elif choice == '1':
        num = int(input("Enter a number: "))
        if num < 0:
            print("Factorial is not defined for negative numbers.")
        else:
            print("Factorial =", mymath.factorial(num))

    elif choice == '2':
        num = int(input("Enter a number: "))
        if mymath.is_prime(num):
            print(num, "is a Prime Number")
        else:
            print(num, "is not a Prime Number")

    elif choice == '3':
        num = int(input("Enter a number: "))
        if num < 0:
            print("Please enter a positive number.")
        else:
            print("Reverse Number =", mymath.reverse_number(num))

    else:
        print("Invalid choice! Please try again.")