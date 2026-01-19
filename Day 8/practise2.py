# Write a function that takes a string and returns the count of vowels and
# consonants separately.

#shivani11
def func(userinput):
    vowels = "aeiouAEIOU"
    vcount = 0
    ccount = 0
    for char in userinput:  # for each character in the string
        if char.isalpha(): #  # check if the character is an alphabet
            if char in vowels:
                vcount += 1
            else:
                ccount += 1
    return vcount, ccount


vowels, consonants = func("Hello World")
print("Vowels:", vowels)
print("Consonants:", consonants)


#
def greet():
    print("Hello Smya!")


result = greet()
print(result)




















































































