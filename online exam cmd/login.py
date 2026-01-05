def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    with open("students.txt", "r") as file:
        for line in file:
            user, pwd = line.strip().split(",")
            if username == user and password == pwd:
                print("Login successful")
                return True

    print("Invalid username or password")
    return False
