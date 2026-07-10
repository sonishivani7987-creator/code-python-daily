# Remove Second and Second-Last Character from String
# Write a function remove_second_and_second_last(s) that receives a string s and returns a new string obtained after removing the second character (index1) and the second-last character (index len(s)-2).
# Assume the string will have atleast 4 characters
# NOTE: This is a functiontype question; you do not need to read input or print output, just implement the function.
# Examples
# remove_second_and_second_last("abcdef") -> "acdf"
# (remove 'b' at index1 and 'e' at index4)
# remove_second_and_second_last("abcd") -> "ad"
# (remove 'b' at index1 and 'c' at index2)

# idea

# 👉 String ko 3 parts me tod do:
# first character → s[0]
# middle part (skip 2nd & 2nd-last)
# last character → s[-1]

def remove_second_and_second_last(s):
    return s[0] + s[2:-2] + s[-1]