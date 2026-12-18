# Accept a multi-word paragraph and a candidate password.
# Using string slicing and built-in string methods, generate a
# report showing: word/sentence count, character breakdown
# (uppercase, lowercase, digits, special symbols, spaces),
# palindrome words, reversed words, and a masked preview
# (e.g., email/phone masking). Evaluate the password against
# 5 security rules (length ≥ 10, mixed case, digit, symbol, no
# spaces) and assign a strength score out of 5.



text = input("Enter a paragraph: ")
password = input("Enter candidate password: ")
words = text.split()
sentences = text.count('.') + text.count('?') + text.count('!')
upper = lower = digit = special = space = 0
for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digit += 1
    elif ch.isspace():
        space += 1
    else:
        special += 1
print("\n--- TEXT REPORT ---")
print("Word count:", len(words))
print("Sentence count:", sentences)
print("Uppercase:", upper)
print("Lowercase:", lower)
print("Digits:", digit)
print("Special symbols:", special)
print("Spaces:", space)
print("\nPalindrome words:")
for w in words:
    w = w.strip(".,!?;:").lower()
    if len(w) > 1 and w == w[::-1]:
        print(w, end=" ")
print("\n\nReversed words:")
for w in words:
    print(w[::-1], end=" ")
print("\n\nMasked Preview:")
print(text[:3] + "*" * max(0, len(text) - 3))
print("\n--- PASSWORD REPORT ---")
score = 0
rules = [
    (len(password) >= 10, "Length >= 10"),
    (any(c.isupper() for c in password) and
     any(c.islower() for c in password), "Mixed case"),
    (any(c.isdigit() for c in password), "Contains digit"),
    (any(not c.isalnum() and not c.isspace()
         for c in password), "Contains symbol"),
    (" " not in password, "No spaces")
]
for valid, rule in rules:
    if valid:
        score += 1
        print(rule, ": Passed")
    else:
        print(rule, ": Failed")
print("Password Strength:", score, "/ 5")
if score == 5:
    print("Strong Password")
elif score >= 3:
    print("Medium Password")
else:
    print("Weak Password")
