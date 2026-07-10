# # Count Strings with Length Divisible by Either 3 or 5
# Write a function count_strings_length_divisible_by_3_or_5(strings) that takes a list of strings and counts how many strings have lengths divisible by either 3 or 5.
# Examples
# strings = [
#     "misunderstanding", "inconsiderately", 
#     "characters", "computers"
# ]
# print(count_strings_length_divisible_by_3_or_5(strings

def count_strings_length_divisible_by_3_or_5(strings):
    count = 0
    
    for s in strings:
        if len(s) % 3 == 0 or len(s) % 5 == 0:
            count += 1
            
    return count