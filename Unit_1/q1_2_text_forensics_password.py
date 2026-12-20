# ==============================================================================
# Name            : Manjeet Kumar
# ERP / Roll No   : RU-25-11746
# Unit            : Unit 1 - Python Fundamentals, Strings & Tuples
# Question Number : 1.2 - Text Forensics & Password Policy Auditor
# ==============================================================================

"""Analyze a multi-word paragraph and audit a candidate password against 5 rules."""

import string


def mask_token(token: str) -> str:
    """Mask email addresses or phone-like digit sequences using string slicing."""
    if "@" in token and "." in token:
        local, domain = token.split("@", 1)
        if len(local) <= 2:
            masked_local = "*" * len(local)
        else:
            masked_local = local[0] + "*" * (len(local) - 2) + local[-1]
        return f"{masked_local}@{domain}"

    digits_only = "".join(ch for ch in token if ch.isdigit())
    if len(digits_only) >= 7 and len(digits_only) == len(token.strip(".,!?;:")):
        return "*" * (len(digits_only) - 4) + digits_only[-4:]

    return token


def analyze_paragraph(paragraph: str) -> None:
    """Print word/sentence counts, character breakdown, palindromes, and masked preview."""
    words_raw = paragraph.split()
    cleaned_words = [w.strip(string.punctuation) for w in words_raw if w.strip(string.punctuation)]
    sentence_count = sum(paragraph.count(end_mark) for end_mark in (".", "!", "?"))
    if sentence_count == 0 and cleaned_words:
        sentence_count = 1

    upper_count = sum(1 for ch in paragraph if ch.isupper())
    lower_count = sum(1 for ch in paragraph if ch.islower())
    digit_count = sum(1 for ch in paragraph if ch.isdigit())
    space_count = sum(1 for ch in paragraph if ch.isspace())
    special_count = len(paragraph) - (upper_count + lower_count + digit_count + space_count)

    palindromes = [w for w in cleaned_words if len(w) > 1 and w.lower() == w.lower()[::-1]]
    reversed_words = [w[::-1] for w in cleaned_words]
    masked_preview = " ".join(mask_token(tok) for tok in words_raw)

    print("\n--- Text Forensics Report ---")
    print(f"Word Count         : {len(cleaned_words)}")
    print(f"Sentence Count     : {sentence_count}")
    print(f"Uppercase Letters  : {upper_count}")
    print(f"Lowercase Letters  : {lower_count}")
    print(f"Digits             : {digit_count}")
    print(f"Spaces             : {space_count}")
    print(f"Special Symbols    : {special_count}")
    print(f"Palindrome Words   : {palindromes if palindromes else 'None'}")
    print(f"Reversed Words     : {' '.join(reversed_words)}")
    print(f"Masked Preview     : {masked_preview}")


def audit_password(password: str) -> None:
    """Evaluate password against 5 security rules and print a score out of 5."""
    rules = {
        "Length >= 10": len(password) >= 10,
        "Mixed Case (Upper & Lower)": any(c.isupper() for c in password) and any(c.islower() for c in password),
        "Contains Digit": any(c.isdigit() for c in password),
        "Contains Special Symbol": any(not c.isalnum() and not c.isspace() for c in password),
        "No Spaces": not any(c.isspace() for c in password),
    }

    score = sum(1 for passed in rules.values() if passed)
    if score == 5:
        rating = "Strong"
    elif score >= 3:
        rating = "Moderate"
    else:
        rating = "Weak"

    print("\n--- Password Policy Audit ---")
    for rule_name, passed in rules.items():
        status = "PASS" if passed else "FAIL"
        print(f"  [{status}] {rule_name}")
    print(f"Strength Score     : {score}/5 ({rating})")


def main() -> None:
    print("==============================================")
    print("  Unit 1 | Q1.2 Text Forensics & Pass Auditor ")
    print("  Manjeet Kumar | ERP: RU-25-11746            ")
    print("==============================================")

    paragraph = input("Enter a multi-word paragraph: ").strip()
    if not paragraph:
        paragraph = "Madam Arora teaches level 2 Python! Contact manjeet.kumar@example.com or 9876543210."
        print(f"Using sample paragraph: {paragraph}")

    password = input("Enter a candidate password: ")
    analyze_paragraph(paragraph)
    audit_password(password)


if __name__ == "__main__":
    main()
