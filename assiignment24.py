# Write a function is_pangram that takes a string text as input and returns True if the string is a pangram, False otherwise.
# A pangram is a sentence containing every letter of the alphabet at least once.
# NOTE: This is a function type question, you don't have to take input or print the output, just have to complete the required function definition.
# Example
# >>> is_pangram("the quick brown fox jumps over the lazy dog")
# True
# >>> is_pangram("this is not a pangram")
# False
# >>> is_pangram("abcdefghijklmnopqrstuvwxyz")
# True 
# >>> is_pangram("zyxwvutsrqponmlkjihgfedcba")
# True 


# 👉 Aisi string jisme a–z ke saare 26 letters kam se kam 1 baar aaye   


def is_pangram(text):
    text = text.lower()   # small letters me convert
    
    letters = set()       # unique letters store karne ke liye
    
    for ch in text:
        if 'a' <= ch <= 'z':   # sirf alphabets
            letters.add(ch)
    
    return len(letters) == 26