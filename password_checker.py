import re

def check_password_strength(password):
    if len(password) < 8:
        return "Weak: Password must be at least 8 characters."

    if not re.search(r"[A-Z]", password):
        return "Weak: Add at least one uppercase letter."

    if not re.search(r"[a-z]", password):
        return "Weak: Add at least one lowercase letter."

    if not re.search(r"[0-9]", password):
        return "Weak: Add at least one number."

    if not re.search(r"[@$!%*?&]", password):
        return "Weak: Add at least one special character."

    return "Strong Password ✔️"

password = input("Enter a password to check: ")
print(check_password_strength(password))
