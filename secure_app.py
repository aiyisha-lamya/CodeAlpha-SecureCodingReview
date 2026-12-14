def validate_username(username):
    if not isinstance(username, str):
        return False
    return username.isalnum() and 3 <= len(username) <= 20


def check_password_strength(password):
    if not isinstance(password, str):
        return "Invalid input"

    if len(password) < 8:
        return "Weak"

    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)

    if has_upper and has_lower and has_digit:
        return "Strong"

    return "Moderate"


def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero is not allowed."


if __name__ == "__main__":
    print("Secure Coding Review Project")
    print("Username validation:", validate_username("Aiyisha123"))
    print("Password feedback:", check_password_strength("Example123"))
    print("Safe division:", safe_divide(10, 2))
