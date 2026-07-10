# Assignment 1: Functions and Data Structures

# 1. find_min: Find the minimum value in a list of integers.
# Input: A list of integers.
# Output: An integer, the minimum value in the list.

def find_min(lst):
    minimum = lst[0]   #intialize
    for num in lst:
        if num < minimum:
            minimum = num
    return minimum



# 2. odd_increment_even_decrement_no_modify: Increment all the odd numbers in a list by 1 and decrement all the even numbers by 1, without modifying the original list.
# Input: A list of integers.
# Output: A new list of integers with the modified values. 

def odd_increment_even_decrement_no_modify(lst):
    result = []
    for num in lst:
        if num % 2 == 0:
            result.append(num - 1)
        else:
            result.append(num + 1)
    return result




# 3. odd_square_even_double_modify: Square all the odd numbers and double all the even numbers in a list, modifying the list in place.
# Input: A list of integers.
# Output: None (the input list is modified in place).

def odd_square_even_double_modify(lst):
    for i in range(len(lst)):
        if lst[i] % 2 == 0:
            lst[i] = lst[i] * 2    # we can also use append 
        else:
            lst[i] = lst[i] ** 2



# 4. more_than_two_unique_vowels: Given a string of comma-separated words, return a set containing words that have more than two unique vowels.
# Input: A string of comma-separated words.
# Output: A set of words with more than two unique vowels.

def more_than_two_unique_vowels(s):
    vowels = set('aeiou')
    result = []
    words = s.split(',')

    for word in words.lower():
        unique_vowels = set()
        for char in word:
            if char in vowels:
                unique_vowels.add(char)
        if len(unique_vowels) > 2:
            result.append(word.strip())
    return set(result)



# 5. sum_of_list_of_lists: Given a list of lists of integers, find the sum of all the integers in all the lists.
# Input: A list of lists of integers.
# Output: An integer, the sum of all the integers in the nested lists.

def sum_of_list_of_lists(lst):
    total = 0
    for sublist in lst:
        for num in sublist:
            total += num
    return total



# 6. flatten: Flatten a list of lists into a single list.
# Input: A list of lists.
# Output: A single flattened list.
def flatten(lst):
    result = []
    for sublist in lst:
        for item in sublist:
            result.append(item)
    return result





# 7. all_common: Find the common characters that are present in all strings in a list of strings and return them as a string in ascending order.
# Input: A list of strings.
# Output: A string containing common characters in ascending order.


def all_common(lst):
    common = set(lst[0])   # Initialize the common set with characters from the first string
    
    for word in lst[1:]:
        common = common.intersection(set(word))
    
    return ''.join(sorted(common))


# 8. vocabulary: Given a list of sentences (with only alphabets and spaces), find the vocabulary (list of unique words) and return it as a set.
#  Convert all words to lowercase before adding to the vocabulary.
# Input: A list of sentences.
# Output: A set of unique words in lowercase.


def vocabulary(sentences):
    vocab = set()
    
    for sentence in sentences:
        words = sentence.lower().split()
        for word in words:
            vocab.add(word)
    
    return vocab











































































































