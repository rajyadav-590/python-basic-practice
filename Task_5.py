
# part 1
print("Numbers from 1 to 20:")

for i in range(1, 21):
    print(i,end=" ")


# part 2
try:
    print()
    num = int(input("Enter a number: "))

    print(f"\nMultiplication Table of {num}\n")

    for i in range(1, 11):
        print(f"{num} x {i} = {num * i}")

except ValueError:
    print("Error: Please enter a valid integer.")

except Exception as e:
    print("An unexpected error occurred:", e)



# part 3
num = 2
print("Even numbers from 1 to 50:")

while num <= 50:
    print(num,end=" ")
    num += 2