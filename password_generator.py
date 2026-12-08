# TASK 3: PASSWORD GENERATOR

import secrets
import string

print("========== PASSWORD GENERATOR ==========")

try:
    length = int(input("Enter password length (minimum 4): "))

    if length < 4:
        print("Please enter a length of at least 4 characters.")
    else:
        # Ensure at least one character from each character group.
        password_chars = [
            secrets.choice(string.ascii_lowercase),
            secrets.choice(string.ascii_uppercase),
            secrets.choice(string.digits),
            secrets.choice(string.punctuation)
        ]

        all_characters = (
            string.ascii_lowercase
            + string.ascii_uppercase
            + string.digits
            + string.punctuation
        )

        for _ in range(length - 4):
            password_chars.append(secrets.choice(all_characters))

        # Securely shuffle the selected characters.
        secrets.SystemRandom().shuffle(password_chars)
        password = "".join(password_chars)

        print("Generated Password:", password)

except ValueError:
    print("Please enter a valid whole number.")

print("Thank you for using Password Generator!")
