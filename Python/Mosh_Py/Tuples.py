# We can't add new items and can't remove existing items
# We say Tuples are "immutable"

Tuple = (10, 10, 20, 30)
print(Tuple[2])     # We can access item by an index

print(Tuple.index(20))      # to know the index of an item in an Tuple

print(Tuple.count(10))      # To know the count of same items