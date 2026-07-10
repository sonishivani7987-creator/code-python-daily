# Combine First and Last Two Chars of a string
# Given a string s, create and return a new string made of the first two and last two characters from the original string.
# If the string length is less than four, return an empty string.
# Example
# s = 'Programming'
# The first two characters are 'Pr' and the last two are 'ng'. The result is 'Prng'.
n = input() 
def combine_first_last_two(s:str):
    if len(s) < 4:
        return ""
    
    return s[:2] + s[-2:]

result = combine_first_last_two(n)
print(result)
