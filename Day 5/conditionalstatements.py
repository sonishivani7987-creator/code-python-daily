# conditional statements  
  
marks= 99 

if(marks>=90):
    print("Grade A") 
elif(marks>=80):
    print("Grade B")
elif(marks>=70):
    print("Grade C")    
elif(marks>=60):
    print("Grade D")  


age= 18    
if(age>=18):
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
 
print("End of the program")   


#Practice Question 1
#Write a Python program that takes a number as input and prints:
#“Positive” if number > 0
#“Zero” if number == 0
#“Negative” if number < 0


number = float(input("Enter a number: "))

if(number>0):
    print("Positive")
elif(number==0):
    print("Zero")
else:
    print("Negative")