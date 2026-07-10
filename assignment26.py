# Rotate Matrix Clockwise 90 degree
# Write a program to rotate the matrix in 90 degree clockwise direction. The program should handle both square and non-square (rectangular) matrices.
# NOTE: This is an I/O type question, you need to write the whole code for taking input and printing the output.
# Input Format
# The first line contains the size of the matrix i.e) m x n.
# The next m lines each contain the element of the matrix.
# Output Format
# The output has to be n x m rotated matrix
# Example
# Input
# 3 3
# 1 2 3
# 4 5 6
# 7 8 9
# Output
# 7 4 1
# 8 5 2
# 9 6 3
# Explanation
# When you rotate a matrix 90 degrees clockwise, you are essentially transforming the matrix so 
# that the columns of the original matrix become the rows of the rotated matrix, but in reverse order.


#column uthao + reverse karo = rotated row

# print(*row)
# 👉 Har element alag-alag print hua (space ke saath)


# input lena
m, n = map(int, input().split())

matrix = []
for _ in range(m):
    row = list(map(int, input().split()))
    matrix.append(row)

# transpose + reverse
rotated = []

for j in range(n):   # columns
    new_row = []
    for i in range(m-1, -1, -1):   # bottom to top
        new_row.append(matrix[i][j])
    rotated.append(new_row)

# output print
for row in rotated:
    print(*row)
