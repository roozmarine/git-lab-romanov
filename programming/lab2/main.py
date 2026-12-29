#var 32
from random import randint

# 1
n = int(input('Enter n: '))
array = [randint(1, 10) for _ in range(n)]
even_count = 0
odd_count = 0

print(f'n = {n}, array: {array}')

for number in array:
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

print(f'Quantity of even: {even_count}, quantity of odd: {odd_count}')

if even_count > odd_count:
    print('More even nums')
elif even_count < odd_count:
    print('More odd nums')
else:
    print('Quantity of nums is equal')

# 2
n = int(input('Enter n: '))
x = [randint(1, 10) for _ in range(n)]
y = [randint(1, 10) for _ in range(n)]
equal_count = 0

print(f'Old x: {x}\nOld y: {giy}\n')

for i in range(n):
    if x[i] != y[n - i - 1]:
        x[i], y[n - i - 1] = y[n - i - 1], x[i]
    else:
        equal_count += 1

print(f'New x: {x}\nNew y: {y}\nCounts of equal = {equal_count}')

# 3
n = int(input('Enter n: '))
a = [randint(1, 10) for _ in range(n)]

print(f'Array a: {a}')

first_min = min(a)
a.remove(first_min)
second_min = min(a)
total = first_min + second_min

print(f'Sum of two minimums: {total}')

# 4
n = int(input('Enter n: '))
limit = float(input('Enter a limit: '))
array = [randint(1, 10) for _ in range(n)]
is_found = False

print(f'Array is {array}, limit is: {limit}')

for i in range(n):
    if array[i]**2 > limit:
        is_found = True
        print(f'Index is {i + 1}')
        break

if is_found == False:
    print("There's no required nums")
