numbers = [1, 2, 3, 4, 5, 100, 20]

lar_no = numbers[0]
for i in numbers:
    if i>lar_no:
        lar_no = i
print(f'The Largest number in the list is {lar_no}')
print("\t")
# We can also use max function
print(max(numbers))