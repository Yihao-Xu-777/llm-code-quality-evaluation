def is_palindrome(s):
    normalized = s.replace(" ", "").lower()
    return normalized == normalized[::-1]