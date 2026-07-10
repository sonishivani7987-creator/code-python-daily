Write a function named primes_galore that accepts a list L of non-negative integers as argument and returns the number of primes that are located at prime indices in L.
For example:
L = [1, 3, 11, 18, 17, 23, 6, 8, 10]
The prime indices in the list are 
2
,
3
,
5
,
7
2,3,5,7. Of these, there are prime numbers at the indices 
2
2 and 
5
5. Therefore, the function should return the value 
2
2 in this case.

👉 List me un positions (indices) ko dekho jo prime hain, aur un positions par jo numbers bhi prime hain unko count karo



def primes_galore(L):
    count = 0

    for i in range(len(L)):

        # check if index i is prime
        if i > 1:
            is_index_prime = True
            for j in range(2, i):
                if i % j == 0:
                    is_index_prime = False
                    break
        else:
            is_index_prime = False

        # check if value is prime
        num = L[i]    # get the number at index i
        if num > 1:
            is_num_prime = True
            for j in range(2, num):
                if num % j == 0:
                    is_num_prime = False
                    break
        else:
            is_num_prime = False

        # final check
        if is_index_prime and is_num_prime:
            count += 1

    return count