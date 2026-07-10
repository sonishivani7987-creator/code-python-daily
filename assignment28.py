# Check For Greeting Prefix
# Write a function starts_with_greeting(s) that takes a string s and checks whether it starts with "Hello " or "Hi ".
# The function should return True if the string has the specified prefix; otherwise, it should return False. Note the space after the greeting.
# N
# Examples
# starts_with_greeting("Hello World") -> True
# Explanation: The string starts with "Hello ".
# starts_with_greeting("Hi There") -> True
# Explanation: The string starts with "Hi ".
# starts_with_greeting("Greetings Earthling") -> False
# Explanation: The string does not start with "Hello " or "Hi ".
# starts_with_greeting("HelloWorld") -> False
# Explanation: The string does not have a space after "Hello".
def starts_with_greeting(s):
    return s.startswith("Hello ") or s.startswith("Hi ")
    