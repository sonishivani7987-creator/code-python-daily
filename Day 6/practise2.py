# Practice Question 2
# You are given a list of programming languages:
# ["Python", "Java", "C++", "Python", "Java", "C"]
# Convert it into a set and print how many unique languages Divya knows.

languages = ["Python", "Java", "C++", "Python", "Java", "C"]
print(type(languages))

unique_languages = set(languages) #converting list to set
print(type(unique_languages))

print(unique_languages)
print("Unique languages Divya knows:", unique_languages) 
print("Number of unique languages Divya knows:", len(unique_languages)) 
