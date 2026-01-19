# Print a countdown before something “exciting” happens (like “Launching...” or
# “Happy New Year!”).
# Concepts Used: for loop, range(), and the time module.


import time

count = int(input("Enter the starting number for the countdown: "))

print("/n countdown starts now :")

for i in range(count, 0, -1):
    print(i)
    time.sleep(1)  # Pause for 1 second between numbers


print("/n  wohoo!  Happy New Year")




