password = input("Enter your password:")

while password != "Simple":
    print("Wrong password, try again.")
    password = input("Enter your password:")
else:
    print("Welcome to the system!")