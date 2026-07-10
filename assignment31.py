# Make Word Using Last Characters of Words with Minimum Length and Starting Character
# Given a minimum length l and a character c, consider only those words that have at least l characters and start with the character c (case-sensitive).
# From each selected word take its last character and concatenate them in the order the words appear in the input.
# Output the resulting word. If no word satisfies the criteria, output an empty line.
# Input Format
# The first line contains an integer l (the minimum required length) and a single character c (the required starting letter), separated by a space.
# The second line contains an integer n the number of words that follow.
# Each of the next n lines contains one word.
# Output Format
# A single line the concatenation of the last characters of all qualifying words (or an empty line if there are none).
# Example
# 3 a
# 5
# apple
# ant
# banana
# anchor
# cat
# Output
# etr
# Explanation: apple, ant and anchor satisfy the conditions; their last characters are e, t and r, which form the word etr.

# umhe kya karna hai?

# Har word ke liye check karo:

# Length ≥ l
# Word c se start hota ho
# 👉 Agar dono condition satisfy:
# us word ka last character lo
# result me add karo



# input lena
l, c = input().split()
l = int(l)

n = int(input())   # it shows no. of words

result = ""

for _ in range(n):
    word = input()
    
    if len(word) >= l and word.startswith(c):
        
        result += word[-1]

print(result)



l, c = input().split()
l = int(l)

n= int(input())
result = ""
 for _ in range(n):
    word = input()

    if len(word) >= l and word.startswith(c):
        result += word[-1]
print(result)
























