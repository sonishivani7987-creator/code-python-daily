# Write a program to print numbers from 1 to 50, but print "shivani"
# instead of numbers that are multiples of 5.
# Example Output: 1 2 3 4 shivani 6 7 8 9 shivani ...


i = 1
while i <= 50:
    if i % 5 == 0:
        print("shivani")
    else:
        print(i)
    i += 1