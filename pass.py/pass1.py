import re

def check_password_strength(password):
    # Initialize strength criteria
    length_criteria = len(password) >= 8
    upper_criteria = re.search(r'[A-Z]', password) is not None
    lower_criteria = re.search(r'[a-z]', password) is not None
    digit_criteria = re.search(r'\d', password) is not None
    special_criteria = re.search(r'[!@#$%^&*(),.?":{}|<>]', password) is not None

    # Calculate strength score
    strength_score = sum([length_criteria, upper_criteria, lower_criteria, digit_criteria, special_criteria])

    # Determine strength level
    if strength_score < 3:
        return "Weak"
    elif strength_score == 3:
        return "Moderate"
    else:
        return "Strong"

# Example usage
if __name__ == "__main__":
    password = input("Enter a password to check its strength: ")
    strength = check_password_strength(password)
    print(f"Password strength: {strength}")