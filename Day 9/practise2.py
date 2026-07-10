# Write a program to read a text from a given file certificate.txt
# and find whether it contains the word live.

file = open("certificate.txt","r")
dataoffile = file.read()
dataoffile = dataoffile.lower()

if "live" in dataoffile:
    print("yes live word is present in the  file")
else:
    print("no")

    # what happens if yiu open a non existing file in "r" mode?
    # show error