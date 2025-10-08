#PASSWORD STRENGTH CHECKER
import re
def check_password_strength(password):
    if len(password)<8:
        return "Weak password, Must be atleast 8 characters"

    if not any(char.isdigit() for char in password):
        return "Weak: Password must contain a digit"

    if not any(char.isupper() for char in password):
        return "Weak: Password must contain an upperCase character"

    if not any(char.islower() for char in password):
        return "Weak: Password must contain an lowerCase character"

    if not re.search(r'[!@#$%^&*(){<>.?]', password):
        return "Medium: password must contain a special Char"

    return "Strong: Your password is secured!"


def password_checker():
    print("Welcome to the PASSWORD_STRENGTH_CHECKER")

    while True:
        password = input("Enter your password (or type 'exit' to quit):")
        if password.lower()== 'exit':
            print("Thanks for using RAIMA's Tool")
            break

        result = check_password_strength(password)
        print(result)

# RUN THE PASSWORD CHECKER TOOL
if __name__ == "__main__":
    password_checker()
