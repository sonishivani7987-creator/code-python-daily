# Write a function is_multiple that takes two integers as input and returns True if either number is a multiple of the other, otherwise False.
# NOTE: This is a function type question, you don't have to take input or print the output, just complete the required function definition.
# Example
# is_multiple(10, 5) → True (10 is a multiple of 5)
# is_multiple(6, 18) → True (18 is a multiple of 6)
# is_multiple(7, 3) → False (neither is a multiple of the other)
# is_multiple(8, 16) → True (16 is a multiple of 8)


def is_multiple(a, b):
    if a % b == 0 or b % a == 0:
        return True
    return False

print(is_multiple(10, 5))  # True    