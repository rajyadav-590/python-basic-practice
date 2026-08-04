def square(num):
    return num ** 2

def average(num1, num2, num3):
    return (num1 + num2 + num3) / 3

try:
    number = float(input("Enter a number to find its square: "))

    print("\nEnter three numbers to calculate their average:")
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    num3 = float(input("Enter third number: "))

    print(f"\nSquare of {number} = {square(number)}")
    print(f"Average of {num1}, {num2}, and {num3} = {average(num1, num2, num3):.2f}")

except ValueError:
    print("Error: Please enter valid numeric values.")

except Exception as e:
    print("An unexpected error occurred:", e)