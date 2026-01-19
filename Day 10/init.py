class student :
    schoolName = " ABC school "


#     def __init__(self):   # always pass self 
#         print("Whenever a new object is created I am called automatically")
#         print(self)

# student1 = student()  #init method will be called
# print(student1.schoolName)
# print("student 1 ", student1)
# student2 = student()    # understood the  concept


    def __init__(self,name , course):   # always pass self   # important
        # print("Whenever a new object is created I am called automatically")
        # print(self)
        self.course = course
        self.name = name
        # print(self.name)
        # print(self.course)


student1 = student( "shivani", "bs degree")  #init method will be called
print("student1 name- ", student1.name)
print("student1 course" , student1.course)


student2 = student( "anuj" , "btech" )
print("student2 name- ", student2.name)
print("student2 course-" , student2.course)






