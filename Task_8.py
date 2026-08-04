try:
    file = open("introduction.txt", "w")

    file.write("Hello!\n")
    file.write("My name is Raj Yadav.\n")
    file.write("I am pursuing B.Tech in CSE (AI & ML).\n")
    file.write("I am interested in Python, Data Analytics, and Machine Learning.\n")
    file.close()

    print("Data written successfully.\n")

    file = open("introduction.txt", "r")

    print("File Contents:\n")
    print(file.read())

    file.close()

except FileNotFoundError:
    print("File not found.")

except PermissionError:
    print("You do not have permission to access the file.")

except Exception as e:
    print("An error occurred:", e)