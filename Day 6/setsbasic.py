food= { "apple", "banana", "cherry" } # set
print(food)
print(type(food))


empty_set = set()
print(empty_set)
print(type(empty_set))   

#  Unordered → no fixed index positions
# Unique → no duplicates
# Mutable → elements can be added or removed


food.add("orange")
print(food)
food.add("banana")  # duplicate
print(food)
food.remove("apple")
print(food)
 