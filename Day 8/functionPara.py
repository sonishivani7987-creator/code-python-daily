
# function definition with parameters
def average(a,b):
    avg = (a + b) / 2
    print("Average:", avg)


# function calling with arguements

average(5,10)
average(20,30)
average(100,200)
average(7,3)
average(15,25)

#
def average(a=2,b=4):  #default parameters
    avg = (a + b) / 2
    print("Average:", avg)



average()  # uses default values 2 and 4
average(10)  # uses 10 for a and default 4 for b
average(20,30)  # uses 20 for a and 30 for b

# Write a function show_age(name, age) that prints: "shivani soni is 21
# years old."

def show_age(name, age):
    print(f"{name} is {age} years old.")

show_age("shivani soni", 21)
show_age("anuj", 25)
show_age("rahul", 19)
show_age("sneha", 22)

def show_age(name = "shivani", age = 21):
    print(f"{name} is {age} years old.")

show_age()  # uses default values
show_age("anuj")  # uses default age
show_age("rahul", 19)  # uses provided values
show_age("shivani soni", 21)


