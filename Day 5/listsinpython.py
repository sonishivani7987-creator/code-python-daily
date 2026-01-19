marks = [87, 64, 33, 95, 76]
foods = ["Samosa", "Pizza", "Burger"]
student = ["Saumya Singh", 21, "Delhi"]   #Each item in a list has an index starting from 0.

print(foods[0])    # Samosa
print(foods[2])    # Burger
print(student[0])  # Saumya Singh
print(student[1])  # 21

print(foods[-1])  # Burger 

print(len(foods))  # 3
print("first value foods list:", foods[0])





#modifying list
foods[1] = "Pasta"
print(foods) #['Samosa', 'Pasta', 'Burger']


#list of slicing
print(marks[1:4])  # [64, 33, 95]
print(marks[1:])   # [64, 33, 95, 76]
print(marks[:4])   # [87, 64, 33, 95]


# strings are immutable but lists are mutable
#str = "Hello"
#str[0] = "h"
#print(str)   # TypeError: 'str' object does not support item assignment

print(max(marks))  #  95
print(min(marks))  #  33
print(sum(marks))  #  355
print(sorted(marks))  # [33, 64, 76, 87, 95]

marks.append(89)
print(marks)  # [87, 64, 33, 95, 76, 89] 
marks.sort() #Sorts list in ascending order   list update
print(marks) 
marks.pop(2)  #Removes element at index
print(marks)
marks.insert(1, 80)
print(marks)
marks.remove(95)  #Removes first occurrence of value
print(marks)
marks.reverse()
print(marks)
#Practice Question 1  
#Write a program that takes names of 3 favorite foods from the user and stores them in a list. Then print the list and its length.
food1 = input("Enter your first favorite food: ")
food2 = input("Enter your second favorite food: ")
food3 = input("Enter your third favorite food: ")
print(food1)
print(food2)
print(food3)

foodlist = [food1, food2, food3]
print(foodlist)
print("Length of foodlist is:", len(foodlist)) 

foodList= []  #
foodList.append(food1)
foodList.append(food2)
foodList.append(food3)
print(foodList)