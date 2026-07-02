import random
import string

passwords = {}

# Load existing password file
try:
    with open("passwords.txt", "r") as file:
        for line in file:
            website, pwd = line.strip().split(":")
            passwords[website] = pwd
except FileNotFoundError:
    pass


# Function to generate a random password
def generate_password(length=12):
    chars = string.ascii_letters + string.digits + "!@#%&"
    password = "".join(random.choice(chars) for _ in range(length))
    return password


while True:
    print("\n----- PERSONAL PASSWORD MANAGER -----")
    print("1. Save Password")
    print("2. View Passwords")
    print("3. Generate Password")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        site = input("Enter website: ")
        pwd = input("Enter password: ")

        passwords[site] = pwd

        with open("passwords.txt", "a") as file:
            file.write(f"{site}:{pwd}\n")

        print("Password Saved Successfully!")

    elif choice == "2":
        if not passwords:
            print("No passwords saved.")
        else:
            print("\nSaved Passwords:")
            for site, pwd in passwords.items():
                print(f"{site} : {pwd}")

    elif choice == "3":
        generated_password = generate_password()
        print("Generated Password:", generated_password)

    elif choice == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid input! Please choose between 1 and 4.")