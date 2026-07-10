# Write a program to print all even numbers between 1 and 50 using a while
# loop.
# (Hint: Use the modulus operator % to check for even numbers.)
# Example Output: 2 4 6 8 ... 50 


i = 2
while i <= 50:
    print(i)
    i += 2
print("loop completed")

# or

i = 1
while i <= 50:
    if i % 2 == 0:
        print(i)
    i += 1
print("loop completed")