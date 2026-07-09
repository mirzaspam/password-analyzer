import os
def clear_screen():
    """Clears the terminal screen regardless of the Operating System."""
    os.system('cls' if os.name == 'nt' else 'clear')
def analyze_password(password):
    """
    Analyzes a password's strength based on length, complexity, and character variety.
    Returns: score (int), has_upper (bool), has_lower (bool), has_numeric (bool), has_special (bool)
    """
    score = 0
    has_upper = False
    has_lower = False
    has_special = False
    num_count = 0

    # 1 -> Length Metric (Max 40 points)
    score += 20
    extra_len = len(password) - 8
    if extra_len > 0:
        score += (extra_len * 2)
    if score > 40:
        score = 40

    # 2 -> Inspecting Character Types & Checking for Forbidden Spaces
    for char in password:
        if char.isspace():
            return -1, False, False, False, False  # Return an error state

        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            num_count += 1
        elif char in "!@#$%^&*()-_=+":
            has_special = True

    # 3 -> Complexity Bonus Tally
    if has_special:
        score += 25
    if has_upper:
        score += 10
    if has_lower:
        score += 10

    # 4 -> Dynamic Number Scaling Metric
    if num_count > 0:
        num_points = 6 + ((num_count - 1) * 3)
        score += num_points

    # Enforce an absolute ceiling of 100 points
    if score > 100:
        score = 100

    # Return the score along with all character tracking flags
    return score, has_upper, has_lower, (num_count > 0), has_special


# --- Main Interactive Application Loop ---
while True:
    clear_screen() # Clears the screen at the start of every new round!
    print("=== Password Security Evaluator ===")
    password = input("Enter your password to evaluate: ")

    # Input Validation: Enforce a minimum length of 8 characters upfront
    if len(password) < 8:
        while True:
            print("[X] Error: Password must be at least 8 characters long.")
            password = input("Enter your password: ")
            if len(password) >= 8:
                break

    # Unpacking all returned values from the function simultaneously
    score, has_upper, has_lower, has_numeric, has_special = analyze_password(password)

    # Handle the space invalidation rule
    if score == -1:
        print("[X] Error: Passwords cannot contain spaces. Please try again.\n")
        continue

    # Display Metrics Summary
    print("\n--- Evaluation Results ---")
    print(f"Overall Security Score: {score}/100")

    # Map numerical scores to risk tiers
    if score <= 45:
        print("Strength Rating: [ WEAK ] - Highly vulnerable to brute-force attacks.")
    elif score <= 65:
        print("Strength Rating: [ MEDIUM ] - Fair protection, but can be optimized.")
    elif score <= 90:
        print("Strength Rating: [ STRONG ] - Good complexity, but extra length or variety will maximize safety.")
    else:
        print("Strength Rating: [ EXCELLENT ] - Industry-Grade cryptographic complexity!")

    # --- Suggestions Engine ---
    # Only display suggestions if the password hasn't reached a perfect score
    if score < 100:
        print("\n--- Suggestions for Improvement ---")
        if len(password) < 12:
            print("-> Increase length: While 8 characters is minimum, 12+ characters exponentially increases security.")
        if not has_upper:
            print("-> Add an uppercase letter (A-Z).")
        if not has_lower:
            print("-> Add a lowercase letter (a-z).")
        if not has_numeric:
            print("-> Include at least one number (0-9).")
        if not has_special:
            print("-> Include a special character (like !, @, #, $, %).")

    print("-" * 35 + "\n")

    # Flow Control: Prompt user for another session round
    choice = input("Would you like to check another password? (y): ").strip().lower()

    if choice == 'y':
        continue
    else:
        print("\nThank you for using the Password Security Evaluator. Stay secure!")
        break