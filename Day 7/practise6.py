# Write a program to print the multiplication table of any number using a while
# loop.
# (Hint: Start i = 1 and run the loop until i <= 10.)

num = int(input("Enter the number for which you want the multiplication table: "))
i = 1
while i <= 10:
    print(num, "x", i, "=", num * i)
    i += 1