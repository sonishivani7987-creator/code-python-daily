# Count Vowels and Consonants in Even Indices
# Given a string s, count the number of vowels and consonants that appear at even indices in the string (0-based indexing). Ignore non-alphabetical characters.
# Implement the function count_vowels_and_consonants_in_even_indices that returns the counts as described above.
# The string s can have both upper and lower case letters.
# NOTE: This is a function type question, you don't have to take input or print the output, just have to complete the required function definition.
# Examples
# "abcdeaeiou" -> (4, 1)
# Characters at even indices are: 'a', 'c', 'e', 'e', 'u'.
# Vowels: 'a', 'e', 'e', 'u' (4 vowels).
# Consonants: 'c' (1 consonant).
# "a11bc11de11" -> (2, 1)
# Characters at even indices are: 'a', '1', 'b', '1', 'd', '1'.
# Vowels: 'a' (1 vowel).
# Consonants: 'b', 'd' (2 consonants).
# "ABCDE" -> (2, 1)
# Characters at even indices are: 'A', 'C', 'E'.
# Vowels: 'A', 'E' (2 vowels).
# Consonants: 'C' (1 consonant).


# 1-line explanation:

# 👉 Even index (0,2,4...) par jo letters hain, unme vowels aur consonants count karo (numbers/symbols ignore karo).

def count_vowels_and_consonants_in_even_indices(s):
    vowels = "aeiouAEIOU"
    v_count = 0
    c_count = 0
    
    for i in range(0, len(s), 2):  # even indices
        ch = s[i]
        
        if ch.isalpha():  # ignore non-letters
            if ch in vowels:
                v_count += 1
            else:
                c_count += 1
                
    return (v_count, c_count)










    for i in range(0, len(s), 2):
        ch = s[i]
        if ch.isalpha():
            if ch in vowels:
                v_count += 1
            else:
                c_count += 1