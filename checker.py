password = input("Enter password to check: ")

score = 0
if len(password) >= 8:
    score += 1
if any(c.isdigit() for c in password):
    score += 1
if any(c.isupper() for c in password):
    score += 1
if any(c in "!@#$%^&*" for c in password):
    score += 1

print("Score:", score, "/ 4")
if score == 4:
    print("Strong password!")
elif score >= 2:
    print("Medium password")
else:
    print("Weak password!")
