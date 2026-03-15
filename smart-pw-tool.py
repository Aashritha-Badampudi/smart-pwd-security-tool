import random
import string

def generate_pwd():
    length=int(input("Enter password length: "))
    char=string.ascii_letters + string.digits + string.punctuation

    pwd = ""

    for i in range(length):
        pwd+=random.choice(char)

    print("\n Generated Password: ",pwd)
    return pwd

def analyze_pwd(pwd):
    score=0
    has_upper = any(c.isupper() for c in pwd)
    has_lower = any(c.islower() for c in pwd)
    has_digit = any(c.isdigit() for c in pwd)
    has_symbol = any(c in string.punctuation for c in pwd)

    print("\nPassword Analysis")

    if has_upper:
        print("✔ Contains uppercase letters")
        score += 1
    else:
        print("✘ No uppercase letters")

    if has_lower:
        print("✔ Contains lowercase letters")
        score += 1
    else:
        print("✘ No lowercase letters")

    if has_digit:
        print("✔ Contains numbers")
        score += 1
    else:
        print("✘ No numbers")

    if has_symbol:
        print("✔ Contains symbols")
        score += 1
    else:
        print("✘ No symbols")

    if len(pwd) >= 12:
        score += 1

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    print("\nPassword Strength:", strength)


while True:

    print("\nSmart Password Security Tool")
    print("1. Generate Password")
    print("2. Analyze Password")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        pwd = generate_pwd()

        print("\nAnalyzing generated password...")
        analyze_pwd(pwd)

    elif choice == "2":

        pwd = input("Enter password to analyze: ")
        analyze_pwd(pwd)

    elif choice == "3":

        print("Exiting program...")
        break

    else:

        print("Invalid choice")