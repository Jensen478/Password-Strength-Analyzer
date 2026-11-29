
import string
import secrets
import getpass

# Common passwords
common_passwords = [
    "password",
    "123456",
    "12345678",
    "qwerty",
    "admin",
    "password123"
]

def generate_password():
    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    # Ensure all character categories are included
    password_chars = [
        secrets.choice(string.ascii_lowercase),
        secrets.choice(string.ascii_uppercase),
        secrets.choice(string.digits),
        secrets.choice(string.punctuation)
    ]

    password_chars += [
        secrets.choice(characters) for _ in range(12)
    ]

    secrets.SystemRandom().shuffle(password_chars)
    return ''.join(password_chars)


def analyze_password(password):

    score = 0
    suggestions = []

    # Check length
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 12 characters.")

    # Check lowercase
    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    # Check uppercase
    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    # Check numbers
    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add numbers.")

    # Check special characters
    if any(c in string.punctuation for c in password):
        score += 1
    else:
        suggestions.append("Add special characters.")

    # Check common passwords
    if password.lower() in common_passwords:
        score = 0
        suggestions.append("Avoid commonly used passwords.")

    # Check repeated characters
    if len(password) != len(set(password)):
        suggestions.append("Avoid excessive repeated characters.")
        score -= 1

    # Determine strength
    if score >= 6:
        strength = "STRONG"
    elif score >= 4:
        strength = "MEDIUM"
    else:
        strength = "WEAK"

    return strength, suggestions


# Main program
print("===== PASSWORD STRENGTH ANALYZER =====")

password = input("Enter your password: ")

strength, suggestions = analyze_password(password)

print("\nPassword Strength:", strength)

if suggestions:
    print("\nSuggestions to improve your password:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("Your password meets the basic checks!")

# Generate a stronger alternative
if strength != "STRONG":
    print("\nSuggested Strong Password:")
    print(generate_password())
