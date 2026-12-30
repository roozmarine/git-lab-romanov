# var 32

# 1

count = 0

while True:
    print('Enter a pair(a, b):')
    a = int(input())
    b = int(input())

    if a == 0 and b == 0:
        break
    if b != 0 and a % b == 0:
        count += 1

print("Nums of pairs::", count)

# 2

while True:
    print('Enter three numbers (a, b, c):')
    a = int(input())
    b = int(input())
    c = int(input())

    if a == 0 and b == 0 and c == 0:
        break
    else:
        if a > 0 and b > 0 and c > 0 and (a + b) > c and (a + c) > b and (c + b) > a:
            print('These numbers can be sides of a triangle.')
        else:
            print("These numbers can't be sides of a triangle.")