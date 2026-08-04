while True:
    try:
        num1 = float(input("\nEnter first number: "))
        num2 = float(input("Enter second number: "))

        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulus (%)")

        choice = int(input("Enter your choice (1-5): "))

        # Perform operation
        if choice == 1:
            print(f"\nResult: {num1} + {num2} = {num1 + num2}")

        elif choice == 2:
            print(f"\nResult: {num1} - {num2} = {num1 - num2}")

        elif choice == 3:
            print(f"\nResult: {num1} * {num2} = {num1 * num2}")

        elif choice == 4:
            print(f"\nResult: {num1} / {num2} = {num1 / num2}")

        elif choice == 5:
            print(f"\nResult: {num1} % {num2} = {num1 % num2}")

        else:
            print("\nInvalid choice! Please select a number between 1 and 5.")

    except ValueError:
        print("\nError: Please enter valid numeric values.")

    except ZeroDivisionError:
        print("\nError: Division or modulus by zero is not allowed.")

    except Exception as e:
        print("\nAn unexpected error occurred:", e)


    repeat = input("\nDo you want to perform another calculation? (Y/N): ").strip().upper()

    if repeat != "Y":
        print("\nThank you for using the calculator. Goodbye!")
        break