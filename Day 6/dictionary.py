# Dictionaries are unordered, mutable (changeable), and don’t allow duplicate keys.
student = {
    "name": " Shivani soni",
    "age": 20,
    "city": "Prayagraj",
    "name": "shreya", #  new Duplicate key   ki  value dega  
    "name": "Anjali"

}
# Accessing Values
print(student["name"])  # Output: Shivani soni
print(student.get("age"))  # Output: 20
print(student["age"])

# Modifying Values
student["age"] = 22
print(student["age"])  # Output: 22
print(student["city"])   # Output: Prayagraj
student["city"] = "Delhi"
print(student["city"])  # Output: Delhi
 

# 
print(type(student))
print(student)

# Adding Key-Value Pairs
student["course"] = "Computer Science"
print(student["course"])  # Output: Computer Science
print(student)

# Removing Key-Value Pairs
del student["city"] 
print(student)  # Output: {'name': 'Anjali', 'age': 22, 'course': 'Computer Science'}
student.pop("age")  #remove using pop method
print(student)  # Output: {'name': 'Anjali', 'course': 'Computer Science'}


print(student.keys())    # Output: dict_keys(['name', 'course'])
print(student.values())  # Output: dict_values(['Anjali', 'Computer Science'])
print(student.items())   # Output: dict_items([('name', 'Anjali'), ('course', 'Computer Science')])
print(student.update({"city": "Lucknow"}))  # Adding city back using update method
print(student)  # Output: {'name': 'Anjali', 'course': 'Computer Science', 'city': 'Lucknow'}

