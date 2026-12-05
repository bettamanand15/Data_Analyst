matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print (matrix)
print("\n")

# too print the value of list in list item
print(matrix[0][1])
print("\n")

# too change the value of list in list item
matrix[0][1] = 20
print(matrix[0][1])
print("\n")

# To print each and every value of list in list item
for row in matrix:
    for item in row:
        print(item)
