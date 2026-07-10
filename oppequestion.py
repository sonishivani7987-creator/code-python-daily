Q1. Write a function named mat_product that accepts five square matrices-A,B,C,D and E-
as input input arguments. It should return the product of these five matrices:

A*B*C*D*E
Note that the order of multiplication matters!
(1) You can assume that the dimensions of all five square matrices will be the same. you can
write any additional functions required to solve the problem.
(2) You do not have to accept input from the user or print the output to the console. You
just have to write a function definition.

def mat_product(A, B, C, D, E):
    matrices = [A, B, C, D, E]
    
    result = matrices[0]
    
    for i in range(1, 5):
        result = multiply(result, matrices[i])
    
    return result     ssirf yahi ko likhe 



Q2.Write a function named mat_sum that accepts three matrices - A,B and C = as
arguments. If the dimensions of all three matrices are not the same, it should return -1. If
the dimensions match, mat_sum should return the sum of the three matrices: A + B +C

You do not have to accept input from the user or print the output to the console. You just
have to write a function definition.


def mat_sum(A, B, C):
    if len(A)!=len(B) or len(B)!=len(C) or len(A[0])!=len(B[0]) or len(B[0])!=len(C[0]):
        return -1
    
    result = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j] + C[i][j])
        result.append(row)
    
    return result


Q3. You are given a CSV file that contains the marks of students in various subjects. The
first line of the file is the header. The first column of the file holds the names of the
students. All other columns correspond to some subjects. Sample file:
Name,CompSci,Architecture,Physics
Ram,80,74,85
Your task is to read the file and store the details as a list of dictionaries. Each element in the
list corresponds to one row of the file. If the file has n lines, the list should have n-1
elements. For example, the first entry in the list corresponds to the second row in the file:
{
"Architecture": 74,
"CompSci": 80,
"Name": "Ram:
"Physics": 85
}
The elements should append to the list in the order in which they appear in the file.

Write a function named file_to_list that accepts the filename as an argument. It should
return the list in the format given above.

def file_to_list(filename):
    result = []
    
    with open(filename, 'r') as f:
        lines = f.readlines()
    
    headers = lines[0].strip().split(',')
    
    for line in lines[1:]:
        values = line.strip().split(',')
        d = {}
        
        for i in range(len(headers)):
            if headers[i] == "Name":
                d[headers[i]] = values[i]
            else:
                d[headers[i]] = int(values[i])
        
        result.append(d)
    
    return result


Q4. Write a function m=named primes_galore that accepts a list L of non-negative integers

as argument and returns the number of primes that are located at prime indices in L. Zero-
indexing is used throughout this problem.

For example:

L = [1, 3, 11, 18, 17, 23, 6 ,8, 10]

The prime indices in the list are 2,3,5,7. Of these are prime numbers at the indices 2 and 5.
Therefore, the functions should return the value 2 in this case.

You do not have to accept input from the user or print the output to the console. You just
have to write a function definition.


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def primes_galore(L):
    count = 0
    
    for i in range(len(L)):
        if is_prime(i) and is_prime(L[i]):
            count += 1
    
    return count  upar wala code samajh nhi aaya 




Q1. Write a recursive function to generate all possible combinations of a given
list of numbers. Test cases:

combinations([1, 2, 3]) -> [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]
combinations([4, 5, 6]) -> [[], [4], [5], [6], [4, 5], [4, 6], [5, 6], [4, 5, 6]]

combinations([2,3]) = [[], [2], [3], [2,3]]  


def combinations(L):
    if L == []:
        return [[]]
    
    first = L[0]
    rest = combinations(L[1:])
    
    result = []
    
    for r in rest:
        result.append(r)           # without first
        result.append([first] + r) # with first
    
    return result


Q2. Write a recursive function to generate all possible permutations of a given string. The
function should take a string as input and return a list of all possible permutations.
Sample Input: "abc"
Sample Output: ["abc", "acb", "bac", "bca", "cab", "cba"]


permutations("bc") = ["bc", "cb"]

def permutations(s):
    if len(s) == 0:
        return [""]
    
    result = []
    
    for i in range(len(s)):
        first = s[i]
        rest = s[:i] + s[i+1:]
        
        for p in permutations(rest):
            result.append(first + p)
    
    return result

Q3. Write a recursive function to find the GCD (greatest common divisor) of two numbers.
Test cases:
gcd(6, 9) -> 3
gcd(12, 18) -> 6
gcd(17, 31) -> 1


gcd(6,9)
→ gcd(9,6)
→ gcd(6,3)
→ gcd(3,0)
→ 3


def gcd(a, b):
    if b == 0:
        return a
    return gcd(b, a % b)

Q4. Write a recursive function to compute the sum of the digits in a given integer. Your
function should take an integer as input and return the sum of its digits.
Example test cases:
sum_digits(123) => 6
sum_digits(9876) => 30
sum_digits(1000) => 1

def sum_digits(n):
    if n == 0:
        return 0
    return (n % 10) + sum_digits(n // 10)


Q5. Write a recursive function to determine if a given integer is prime. Your function
should take an integer as input and return True if it is prime, and False otherwise.

Example test cases:
is_prime(5) => True
is_prime(10) => False
is_prime(17) => True


def is_prime(n, i=2):
    if n < 2:
        return False
    if i*i > n:
        return True
    if n % i == 0:
        return False
    return is_prime(n, i+1)


is_prime(7,2)
   ↓
is_prime(7,3)
   ↓
is_prime(7,4)
   ↓
True

Q6. Write a recursive function to count the number of occurrences of a given character in a
string. The function should take a string and a character as input and return the number of
occurrences.
Sample test cases:

count_char("hello world", "l") returns 3
count_char("programming is fun", "m") returns 0
count_char("python programming", "o") returns


def count_char(s, ch):
    if s == "":
        return 0
    
    if s[0] == ch:
        return 1 + count_char(s[1:], ch)
    else:
        return count_char(s[1:], ch)

non-recursive

def count_char(s, ch):
    count = 0
    for i in range(len(s)):
        if s[i] == ch:
            count += 1
    return count



Q1. Write a Python program to find the longest word in a text file.

def longest_word(file):
    with open(file) as f:
        words = f.read().split()
    return max(words, key=len)  #


Q2. Write a Python program to remove all the blank lines from a text file.

    
    def remove_blank(file):
    with open(file) as f:
        lines = f.readlines()
    
    with open("output.txt", "w") as f:
        for line in lines:
            if line.strip() != "":   #"agar line me actual text hai tabhi use karo"
                f.write(line)


Q3. Write a Python program to find and replace a specific word or phrase in a text file.

def replace_word(file, old, new):
    with open(file) as f:
        data = f.read()
    
    data = data.replace(old, new)
    
    with open("output.txt", "w") as f:
        f.write(data)

Q4. Write a Python program to sort the words in a text file alphabetically.

def sort_words(file):
    with open(file) as f:
        words = f.read().split()
    
    words.sort()
    return words


Q5. Write a program to count the frequency of each word in a given text file, and store the
results in another file sorted by frequency.









Q6. Write a program to encrypt and decrypt a given text file using a simple substitution cipher.



