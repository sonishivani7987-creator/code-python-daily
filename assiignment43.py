# Surround First Two and Last Two with Square Brackets
# Given a string s, you need to surround the first two and the last two characters of the string with square brackets [].
# Assueme the string s will have at least 4 characters.
# NOTE: This is a function type question, you don't have to take input or print the output, just have to complete the required function definition.
# Example
# "hello" -> "[he]l[lo]"
# "python" -> "[py]th[on]"
# "brackets" -> "[br]acke[ts]"
# "four" -> "[fo][ur]"


def surround_with_brackets(s):
    first = s[:2]
    middle = s[2:-2]
    last = s[-2:]
    
    return f"[{first}]{middle}[{last}]"
    