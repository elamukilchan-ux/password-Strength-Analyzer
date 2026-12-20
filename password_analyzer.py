import string

def analyze_password(password):

    score = 0

    common_passwords = [
        "password", "password123", "admin123",
        "qwerty123", "12345678", "welcome123",
        "letmein"
    ]

    is_common = password.lower() in common_passwords

    predictable_patterns = [
        "123456", "12345678", "abcdef",
        "abcdefgh", "qwerty", "987654", "654321"
    ]

    has_pattern = any(
        pattern in password.lower()
        for pattern in predictable_patterns
    )

    has_repeated = any(
        password[i] == password[i+1] == password[i+2]
        for i in range(len(password) - 2)
    )

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    if has_repeated:
        score -= 1

    score = max(0, score)

    if is_common or has_pattern:
        strength = "WEAK"
    elif score >= 5 and len(password) >= 12 and not has_repeated:
        strength = "STRONG"
    elif score >= 3:
        strength = "MEDIUM"
    else:
        strength = "WEAK"

    return score, strength, is_common, has_pattern, has_repeated