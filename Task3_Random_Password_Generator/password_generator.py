import random
import string

def generate_password(length, use_upper, use_lower, use_digits, use_symbols):
    characters = ""

    if use_upper:
        characters += string.ascii_uppercase
    if use_lower:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    password = ''.join(random.choice(characters) for _ in range(length))
    return password


print("===== Random Password Generator =====")

while True:
    try:
        length = int(input("Enter password length (minimum 8): "))

        if length < 8:
            print("Password length must be at least 8.")
            continue

        upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
        lower = input("Include lowercase letters? (y/n): ").lower() == 'y'
        digits = input("Include numbers? (y/n): ").lower() == 'y'
        symbols = input("Include symbols? (y/n): ").lower() == 'y'

        selected = sum([upper, lower, digits, symbols])

        if selected < 2:
            print("Please select at least TWO character types.")
            continue

        password = generate_password(length, upper, lower, digits, symbols)

        print("\nGenerated Password:")
        print(password)

        again = input("\nGenerate another password? (y/n): ").lower()

        if again != 'y':
            print("Thank you for using Password Generator!")
            break

    except ValueError:
        print("Please enter a valid number.")