# Three-Digit Number with Digit-Sum Divisible by k
# Write a function is_three_digit_and_digit_sum_divisible_by_k that takes an positive integer num and a positive integer k and returns True if both conditions are satisfied:
# num is a three digit positive number (i.e., 100 to 999).
# The sum of the decimal digits of num is divisible by k.
# If either condition fails, return False.
# Examples
# is_three_digit_and_digit_sum_divisible_by_k(145, 5)   -> True   # 1+4+5 = 10, 10 % 5 == 0
# is_three_digit_and_digit_sum_divisible_by_k(123, 5)   -> False  # 1+2+3 = 6, 6 % 5 != 0
# is_three_digit_and_digit_sum_divisible_by_k(450, 10)  -> False  # 4+5+0 = 9, 9 % 10 != 0
# is_three_digit_and_digit_sum_divisible_by_k(999, 9)   -> True   # 9+9+9 = 27, 27 % 9 == 0
# is_three_digit_and_digit_sum_divisible_by_k(1040, 5)  -> False  # not a threedigit number
# Note: This is a function-type problem. Do not read from standard input or print anything. Just implement the function.

# Function me 2 condition check karni hai:
# ✅ Condition 1:
# 👉 Number 3-digit hona chahiye
# 100 <= num <= 999
# ✅ Condition 2:
# 👉 Digits ka sum k se divisible ho
# digit_sum % k == 0

def is_three_digit_and_digit_sum_divisible_by_k(num, k):
    # check 3-digit number
    if not (100 <= num <= 999):
        return False
    
    # digit sum
    digit_sum = sum(int(d) for d in str(num))
    
    # check divisible
    if digit_sum % k == 0:
        return True
    else:
        return False
    # check 3-digit number











    if not (100 <= num <= 999):
        return False
    digit_sum = sum(int(d) for d in str(num))
    if digit_sum % k == 0:
        return True
    else:
        return False