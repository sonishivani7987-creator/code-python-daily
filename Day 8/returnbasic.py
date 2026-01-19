# return statement
def multiply(a = 5, b = 10):
    return a*b


result = multiply(2,3)
print("Multiplication:", result)  # prints 6
result = multiply()  # uses default values 5 and 10
print("Multiplication:", result)  # prints 50
result = multiply(7)  # uses 7 for a and default 10 for b
print("Multiplication:", result)  # prints 70


# Write a function square(num) that returns the square of a number.
def square(num):
    return num * num

print("Square of 5:", square(5))  # prints 25


print("Square of 9:", square(9))  # prints 81
print(square(9))





#
def square(num = 25):
    return num * num

print("Square of 5:", square(5))  # prints 25
print(square())