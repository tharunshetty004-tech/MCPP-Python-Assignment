# Q3-Creating a Python Module
# Function to calculate factorial
def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

# Function to check prime number
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

# Function to reverse a number
def reverse_number(n):
    reverse = 0
    while n > 0:
        digit = n % 10
        reverse = reverse * 10 + digit
        n = n // 10
    return reverse