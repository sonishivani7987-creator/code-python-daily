# Write a function add_middle_elems_to_ends_in_even_length_tuple that takes a tuple of even length and performs the following operations:

# Extract the two middle elements.
# Place the first middle element at the beginning and the second middle element at the end.
# Return the newly rearranged tuple.
# NOTE: This is a function type question, you don't have to take input or print the output, just complete the required function definition.

# Example
# add_middle_elems_to_ends_in_even_length_tuple((10, 20, 30, 40)) → (20, 10, 40, 30)
# add_middle_elems_to_ends_in_even_length_tuple(("Lenovo", "Dell", "HP", "Asus")) → ("Dell", "Lenovo", "Asus", "HP")
def add_middle_elems_to_ends_in_even_length_tuple(t):
    n = len(t)
    
    mid1 = n//2 - 1
    mid2 = n//2
    
    return (t[mid1],) + t[:mid1] + t[mid2+1:] + (t[mid2],)   # Rearranged tuple with middle elements at the ends