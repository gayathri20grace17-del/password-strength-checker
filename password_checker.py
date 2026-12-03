# Password Strength Checker by Gayathri

password = input("Enter your password: ")

length = len(password)
has_upper = any(c.isupper() for c in password)
has_lower = any(c.islower() for c in password)
has_digit = any(c.isdigit() for c in password)
has_symbol = any(not c.isalnum() for c in password)

score = 0
if length >= 8:
    score += 1
if has_upper:
    score += 1
if has_lower:
    score += 1
if has_digit:
    score += 1
if has_symbol:
    score += 1

print("\n--- Result ---")
if score == 5:
    print("Strong Password!")
elif score >= 3:
    print("Medium Password! Try adding symbols & numbers")
else:
    print("Weak Password! Please make it stronger")

print(f"Your Score: {score}/5")