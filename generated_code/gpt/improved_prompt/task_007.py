def factorial(n):
    if n < 0:
        return None

    result = 1

    for number in range(2, n + 1):
        result *= number

    return result