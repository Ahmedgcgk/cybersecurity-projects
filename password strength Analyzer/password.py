import re
from getpass import getpass   
from pathlib import Path


file = Path(__file__).parent / "common.txt"
with open(file, encoding="utf-8", errors="ignore") as f:
    COMMON = {line.strip().lower() for line in f if line.strip()}

SEQUENCES = ["abcdefghijklmnopqrstuvwxyz", "0123456789",
             "qwertyuiop", "asdfghjkl", "zxcvbnm"]

def has_sequences(pw):
    pw = pw.lower()
    for i in range(len(pw) - 2):
        chunk = pw[i:i + 3]
        chunk_rev = chunk[::-1]
        for seq in SEQUENCES:
            if chunk in seq or chunk_rev in seq:
                return True
    return False

def analyze(pw,name):
    tips = []
    score = 0
    if len(pw) >= 15:
        score += 3
    elif len(pw) >= 12:
        score += 2
    elif len(pw) >= 8:
        score += 1
    if len(pw) < 15:
        tips.append("Use at least 15 characters.")

    patterns = [r"[a-z]", r"[A-Z]", r"\d", r"[^A-Za-z0-9]"]
    types = sum(1 for p in patterns if re.search(p, pw))
    score += max(types - 1, 0)
    if types < 3 and len(pw) < 15:
        tips.append("Mix in more character types.")

    if re.search(r"(.)\1\1", pw):
        score -= 1
        tips.append("Avoid repeating characters.")
    if has_sequences(pw):
        score -= 1
        tips.append("Avoid sequences like '123' or 'qwe'.")

    if len(pw) < 8:
        score = min(score, 1)
        tips.append("Use at least 8 characters.")
    base = re.sub(r"[^a-z]+$", "", pw.lower())

    if len(name) >= 3 and name.lower() in pw.lower():
        score -= 2
        tips.append("Avoid using your name in the password.")

    if pw.lower() in COMMON or base in COMMON:
        score = 0
        tips.append("This is based on a very common password.")
    if score >= 4:
        strength = "STRONG"
    elif score >= 2:
        strength = "MEDIUM"
    else:
        strength = "WEAK"
    return strength, tips 


password = getpass("Enter a test password: ")
strength, tips = analyze(password)
print("Strength:", strength)
for tip in tips:
    print("-", tip)