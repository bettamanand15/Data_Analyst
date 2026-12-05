numbers = [1, 2, 3, 4, 5 ,5 ,5, 6]

numbers.append(20)
numbers.insert(0, 10)
numbers.insert(3, 50)
numbers.remove(5)

print(numbers.pop())
print(numbers.count(5))
print(numbers)

print(5 in numbers)
print(numbers.index(2))

numbers2 = numbers.copy()
print(numbers2)

numbers.sort()
print(numbers)
numbers.reverse()
print(numbers)
numbers.__reversed__()
print(numbers)