# Lesson 6: Password Strength Checker
# Chalao: python3 lesson6_password_checker.py
import getpass
import math
import re

print("=== AYUSH HACKLAB - Lesson 6: Password Checker ===\n")

password = getpass.getpass("Password likho (screen par nahi dikhega): ")

score = 0
checks = [
    (len(password) >= 12, "Kam se kam 12 characters"),
    (bool(re.search(r"[a-z]", password)), "Chhote letters (a-z)"),
    (bool(re.search(r"[A-Z]", password)), "Bade letters (A-Z)"),
    (bool(re.search(r"\d", password)), "Numbers (0-9)"),
    (bool(re.search(r"[^A-Za-z0-9]", password)), "Symbols (!@#$)"),
]

for passed, label in checks:
    print(f"  {'[OK]' if passed else '[X] '} {label}")
    score += passed

pool = sum([26 if re.search(r"[a-z]", password) else 0,
            26 if re.search(r"[A-Z]", password) else 0,
            10 if re.search(r"\d", password) else 0,
            32 if re.search(r"[^A-Za-z0-9]", password) else 0])
bits = len(password) * math.log2(pool or 1)

print(f"\nScore: {score}/5 | Entropy: {bits:.0f} bits")
print("Verdict:", "STRONG" if score == 5 else "MEDIUM - aur behtar karo" if score >= 3 else "WEAK - turant badlo!")
print("\nTip: passgen 20 se strong password banao, KeePassXC me rakho.")
