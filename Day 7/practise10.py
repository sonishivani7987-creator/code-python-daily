# Write a program that prints the multiplication table of any number entered by
# the user using a for loop.
num = int(input("Enter the number for which you want the multiplication table: "))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)
    