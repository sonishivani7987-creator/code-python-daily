# print how many lines are present in notes.txt
# list ki length  = no. of lines


try:  # so that code will not crash 
    with open ("nes.txt","r") as f:
        listoflines  = f.readlines()
        print("output of readlines function", listoflines )
        print(" number of lines in file " , len(listoflines))
except:
    print("that file does not exist")

#  RENAMING THE FILE
    import os
    # os.rename("report1.txt","shivani.txt")
    # os.remove("report22.txt")    # one of them will run , so that commentout other

# COPY FILE
import shutil
shutil.copy("mast.txt" , "backup_mast.txt")



Online study is a modern method of education using the internet.

Students can learn from home using mobile phones or computers.

It saves time and money because there is no need to travel.

Online classes can be attended anytime and anywhere.

Recorded videos help students revise topics easily.

Online study improves computer and technical skills.

Students can learn from teachers around the world.

It helps students become independent and self-disciplined.

Proper time management is important for online learning.

Online study is useful for skill development and career growth