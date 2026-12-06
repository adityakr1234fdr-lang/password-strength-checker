
import re
import getpass

def check_password_strength(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Add a number.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append("Add a special character.")

    print("\nPassword Strength:")

    if score <= 2:
        print("Weak")
    elif score <= 4:
        print("Moderate")
    else:
        print("Strong")

    if suggestions:
        print("\nSuggestions:")
        for item in suggestions:
            print("-", item)

if __name__ == "__main__":
    password = getpass.getpass("Enter a test password: ")
    check_password_strength(password)
