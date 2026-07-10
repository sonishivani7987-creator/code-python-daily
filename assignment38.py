# Check If the given domain is .com or .in
# Write a function is_dot_com_or_dot_in(domain) that takes a string domain and checks whether it ends with .com or .in.
# The function should return True if the domain has the specified suffix; otherwise, it should return False.

# NOTE: This is a function type question, you don't have to take input or print the output, just have to complete the required function definition.


def is_dot_com_or_dot_in(domain):
    return domain.endswith(".com") or domain.endswith(".in")