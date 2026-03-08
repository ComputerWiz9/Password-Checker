import re

print("\n=== Funny Password Strength Checker===\n")

password = input("Enter a password to test: ")

length = len(password)
has_number = bool(re.search(r"\d", password))
has_upper = bool(re.search(r"[A-Z]", password))
has_special = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))

score = 0

if length >= 8:
    score += 1
if has_number:
    score += 1
if has_upper:
    score += 1
if has_special:
    score += 1

print("\n--- Password Annalysis ---")
print(f"Length: {length}")
print(f"Contains Number: {has_number}")
print(f"Contains Uppercase: {has_upper}")
print(f"Contains Special Character: {has_special}")

print("\n--- Password Strength Result---")

if score == 0 or score == 1:
    print("VERY WEAK")
    print("Your grandma could do better.")
elif score == 2:
    print("Still Weak")
    print("A five year old can do better.")
elif score == 3:
    print("Okay Okay")
    print("You're getting better... Almost.")
else:
    print("STRONG")
    print("You still can't make a better password?")

print("\nThanks for trying my Password Checker!\n")