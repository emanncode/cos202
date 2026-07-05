# ============================================
# COS202 - Mathematical Calculator (MC)
# Name: Ifeoluwa Olajuabeje Emmanuel
# Matric No: 241201054
# ============================================

def calculator():
    while True:
        print("\n==============================")
        print("  MATHEMATICAL CALCULATOR")
        print("==============================")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Power (^)")
        print("6. Modulus (%)")
        print("7. Clear (C)")
        print("8. OFF")
        print("==============================")

        choice = input("Select an option (1-8): ")

        if choice == "8":
            print("\nCalculator turned OFF.")
            break

        elif choice == "7":
            print("\nScreen Cleared.")
            continue

        elif choice in ["1", "2", "3", "4", "5", "6"]:

            try:
                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == "1":
                    print(f"\nResult = {num1 + num2}")

                elif choice == "2":
                    print(f"\nResult = {num1 - num2}")

                elif choice == "3":
                    print(f"\nResult = {num1 * num2}")

                elif choice == "4":
                    if num2 == 0:
                        print("Error! Division by zero is not allowed.")
                    else:
                        print(f"\nResult = {num1 / num2}")

                elif choice == "5":
                    print(f"\nResult = {num1 ** num2}")

                elif choice == "6":
                    print(f"\nResult = {num1 % num2}")

            except ValueError:
                print("Invalid input! Please enter numbers only.")

        else:
            print("Invalid option. Please try again.")


calculator()