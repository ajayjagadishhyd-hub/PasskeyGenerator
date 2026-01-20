import random
import string
import pyperclip

ALL_CHARS = (
    string.ascii_uppercase +
    string.ascii_lowercase +
    string.digits +
    string.punctuation
)

def generate_password(total_len, upper, lower, digits, special):
    min_required = upper + lower + digits + special

    if min_required > total_len:
        raise ValueError("Minimum character count exceeds total password length")

    password = []

    # Add minimum required characters
    password += random.choices(string.ascii_uppercase, k=upper)
    password += random.choices(string.ascii_lowercase, k=lower)
    password += random.choices(string.digits, k=digits)
    password += random.choices(string.punctuation, k=special)

    # Fill remaining length with random characters
    remaining = total_len - min_required
    password += random.choices(ALL_CHARS, k=remaining)

    random.shuffle(password)
    return ''.join(password)


try:
    total_length = int(input("Enter total password length: "))
    upper = int(input("Enter minimum uppercase letters: "))
    lower = int(input("Enter minimum lowercase letters: "))
    digits = int(input("Enter minimum digits: "))
    special = int(input("Enter minimum special characters: "))

    password = generate_password(
        total_length, upper, lower, digits, special
    )

    print("\nGenerated Password:", password)

    pyperclip.copy(password)
    print("Password copied to clipboard ✔")

except ValueError as e:
    print("Error:", e)


