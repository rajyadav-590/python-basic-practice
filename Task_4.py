try:
    marks = float(input("Enter your marks (0-100): "))

    if marks < 0 or marks > 100:
        print("Invalid marks! Please enter marks between 0 and 100.")

    elif marks >= 90:
        print("Grade: A")

    elif marks >= 75:
        print("Grade: B")

    elif marks >= 60:
        print("Grade: C")

    else:
        print("Grade: Fail")

except ValueError:
    print("Error: Please enter a valid numeric value.")

except Exception as e:
    print("An unexpected error occurred:", e)