# Count Words with Matching First/Last but Different Second/Second-Last Letters
# Write a function count_special(words) that receives a list of words (strings) and returns the number of words that satisfy both of the following conditions (the check is case-insensitive):
# The first and the last characters of the word are the same.
# The second character and the secondlast character of the word are different.
# Assume each word has at least two characters.
# NOTE: This is a functiontype question. You do not need to read input or print output; just implement the function and return the required integer.
# Example
# is_equal(count_special(["Bulb", "deed", "civic", "Noon", "lol"]), 1)
# # "Bulb": B == b (yes), u != l (yes) -> counted
# # "deed": d == d (yes), e != e (no) -> not counted
# # "civic": c == c (yes), i != i (no) -> not counted
# # "Noon": N == n (yes), o != o (no) -> not counted
# # result = 1
# is_equal(count_special(["abca", "aXba", "xyzzyx", "abcaXab"]), 2)
# # "abca":   a == a (yes), b != c (yes) -> counted
# # "aXba":   a == a (yes), X != b (yes) -> counted
# # "xyzzyx": x == x (yes), y != y (no)  -> not counted
# # "abcaXab": a == b (no)               -> ignored
# # result = 2


def count_special(words):
    count = 0
    
    for word in words:
        w = word.lower()   # case-insensitive
        
        # condition 1: first == last
        if w[0] == w[-1]:
            
            # condition 2: second != second last
            if len(w) > 2 and w[1] != w[-2]:
                count += 1
    
    return count




















