# is_reverse_combined_palindrome
# Write a function that takes two strings, reverses the first string, concatenates it with the second string,
#  and then check whether the concatenated string is palindrome or not.

# NOTE: This is a function type question, you don't have to take input or print the output, just have to complete the required function definition.

# Example
# is_reverse_combined_palindrome("mad", "am") -> False
# is_reverse_combined_palindrome("dam", "am") -> True

# First string reverse karo
# Usko second string ke saath jodo (concatenate)
# Check karo → palindrome hai ya nahi


def is_reverse_combined_palindrome(s1, s2):
    rev = s1[::-1]          # step 1: reverse
    combined = rev + s2     # step 2: join
    
    return combined == combined[::-1]   # step 3: check palindrome