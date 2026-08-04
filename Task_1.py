try:
    name = input("Enter your name: ").strip()
    college_name = input("Enter your college name: ").strip()
    branch = input("Enter your branch: ").strip()

    if not name or not college_name or not branch:
        raise ValueError("All fields are required.")

    print(f"""
Welcome {name.title()}!
We are delighted to have you here.

Name     : {name.title()}
College  : {college_name.title()}
Branch   : {branch.title()}

We wish you a wonderful learning journey
and great success in your academic and
professional career.

Best of luck!
""")

except ValueError as e:
    print("Error:", e)

except Exception as e:
    print("Unexpected Error:", e)


### simple one

# print("Welcome to the Student Information Program!")
# name = input("Enter your Name: ")
# college = input("Enter your College Name: ")
# branch = input("Enter your Branch: ")
# print("\n----- Student Details -----")
# print("Name         :", name)
# print("College Name :", college)
# print("Branch       :", branch)