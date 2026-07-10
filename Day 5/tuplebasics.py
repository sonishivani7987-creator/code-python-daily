 # A tuple is a like a list in Python, but unlike lists, tuples are immutable, meaning their elements cannot be changed after creation. Tuples are defined by enclosing elements in parentheses ().
tup = (87, 64, 33, 95, 76)  # Tuples use ( ) instead of [ ]
studenttuple = ("shivani", "shiva", "shreya")
emptytuple = ()

print(tup[0])     # 87
print(tup[-1])    # 76

tup1 =()
print(tup1)   # empty tuple
tup2 = (1,)
print(tup2)   # tuple with single element # singletuple
print(type(tup2))  # <class 'tuple'>
print(type(tup1))


print(studenttuple.index("shiva"))  # 1
print(studenttuple.count("shreya"))  # 1



# tup[1] = 100  # This will raise a TypeError because tuples are immutable
# studenttuple[0] = "Riya"  # This will also raise a TypeError