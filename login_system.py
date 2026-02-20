import os

FILE_NAME = "users.txt"

def register():
    username = input("Choose username: ")
    password = input("Choose password: ")

    with open(FILE_NAME, "a") as file:
        file.write(username + "," + password + "\n")

    print("User registered successfully!\n")

def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if not os.path.exists(FILE_NAME):
        print("No users registered yet.\n")
        return

    with open(FILE_NAME, "r") as file:
        users = file.readlines()

    for user in users:
        stored_username, stored_password = user.strip().split(",")
        if username == stored_username and password == stored_password:
            print("Login successful!\n")
            return

    print("Invalid credentials.\n")

while True:
    print("1. Register")
    print("2. Login")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        register()
    elif choice == "2":
        login()
    elif choice == "3":
        break
    else:
        print("Invalid option.\n")
