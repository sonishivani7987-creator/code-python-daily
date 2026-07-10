

file = open("report1.txt","r")   #  
data = file.read()
print("file data :", data)
file.close()      #  no need to use with 


with open("report1.txt", "r")  as f:
    data = f.read()
    print("file data :", data)

with open ("newTextfile.txt","r") as f:   # line by line 
    # line1 = f.readline() 
    # line2 = f.readline()
    # line3 = f.readline()
    # line4 = f.readline()
    # line5 = f.readline()
    # line6 = f.readline()
    # data = f.read()

    # print("line1" , line1)
    # print("line2" , line2)
    # print("line3" , line3)
    # print("line4" , line4)
    # print("line5" , line5)
    # print("line6" , line6)
    # print("file data" ,data)
    
 #      after above comment out  it will run 

    readlinesmethod= f.readlines()
    print(readlinesmethod)      # list of lines 

    











