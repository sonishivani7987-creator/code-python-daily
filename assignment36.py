# Write a Python program that reads two inputs from the user:

# A single line containing a list of integers separated by commas. The line may contain arbitrary spaces around the commas.
# An integer k - the divisor.
# Your task is to build a dictionary that groups the numbers by their remainder when divided by k.

# Each key is a remainder r (0<=r<k) that actually appears among the given numbers.
# The value for a key r is a list of all numbers whose remainder equals r, sorted in ascending order.
# Print the dictionary in ascending order of the keys using the following format (one key per line) with values in ascending order.:

# key1 - val1,val2,...
# key2 - val1,val2,...
# ...
# There must be no extra spaces around the dash or the commas.

# input: numbers (comma-separated) + integer k
# Kaam:
# Har number ka remainder (num % k) nikaalo
# Same remainder wale numbers ko group karo
# Har group ko ascending sort karo
# Output sorted keys ke order me print karo



n = input()
# input lena
nums = input().split(',')
k = int(input())

# spaces remove + int me convert
numbers = []
for x in nums:
    numbers.append(int(x.strip()))   # strip() se spaces remove kar diye

# dictionary banani hai
result = {}

for num in numbers:
    r = num % k   # remainder
    
    if r not in result:
        result[r] = []
    
    result[r].append(num)

# values sort karo
for key in result:
    result[key].sort()

# keys sort karke print karo
for key in sorted(result):
        values = ",".join(map(str, result[key]))
        print(f"{key} - {values}")















