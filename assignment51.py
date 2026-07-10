# Last Word in a Given Sentence That Starts with Uppercase Letter
# Given a sentence, find the last word that starts with an uppercase letter. If no such word exists, return None. Words in the sentence are separated by spaces. Assume no punctuations will be present.
# NOTE: This is a function type question, you don't have to take input or print the output, just have to complete the required function definition.
# Example
#     • "This is a Test sentence" --> "Test" last word that starts with an uppercase letter.
# "no uppercase words here", the result should be None.
# Explanation
#     • Words are separated by spaces, so we split the sentence into words.
#     • We check each word to see if it starts with an uppercase letter.
#     • We keep track of the last word that meets this condition.



def last_uppercase_word(s):
    result = None
    
    for word in s.split():
        if word[0].isupper():
            result = word     # last word hi store karega 
            
            
    return result










1-line logic:

👉 Sentence me se last word dhoondo jo uppercase letter se start hota ho, warna None return karo