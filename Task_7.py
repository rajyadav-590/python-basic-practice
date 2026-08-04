# String operations
try:
    text = input("Enter a string: ")

    print("\nOriginal String:", text)
    print("Upper Case:", text.upper())
    print("Lower Case:", text.lower())

    old = input("\nEnter the word to replace: ")
    new = input("Enter the new word: ")
    print("After Replace:", text.replace(old, new))

    find_word = input("\nEnter the word to find: ")
    position = text.find(find_word)

    if position != -1:
        print(f"'{find_word}' found at index {position}.")
    else:
        print(f"'{find_word}' not found.")

except Exception as e:
    print("Error:", e)


# List operations
try:
    numbers = [10, 30, 20]

    print("Original List:", numbers)

    element = int(input("Enter a number to append: "))
    numbers.append(element)
    print("After Append:", numbers)

    remove_element = int(input("Enter a number to remove: "))
    if remove_element in numbers:
        numbers.remove(remove_element)
        print("After Remove:", numbers)
    else:
        print("Element not found.")

    numbers.sort()
    print("Sorted List:", numbers)

except ValueError:
    print("Please enter valid numbers.")


# Tuple creation
student = ("Raj", 21, "CSE (AI & ML)")

print("Tuple:", student)

print("First Element:", student[0])
print("Second Element:", student[1])
print("Third Element:", student[2])


# dictionary sorting student information
try:
    student = {
        "Name": input("Enter Name: "),
        "Roll No": input("Enter Roll Number: "),
        "College": input("Enter College Name: "),
        "Branch": input("Enter Branch: ")
    }

    print("\nStudent Information")
    for key, value in student.items():
        print(f"{key}: {value}")

except Exception as e:
    print("Error:", e)


#Set operations
try:
    fruits = {"Apple", "Banana", "Mango"}

    print("Original Set:", fruits)

    fruit = input("Enter a fruit to add: ")
    fruits.add(fruit)
    print("After Add:", fruits)

    remove_fruit = input("Enter a fruit to remove: ")

    if remove_fruit in fruits:
        fruits.remove(remove_fruit)
        print("After Remove:", fruits)
    else:
        print("Fruit not found in the set.")

except Exception as e:
    print("Error:", e)
