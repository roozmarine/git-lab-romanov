# var 32

# 1

count = 0

while True:
    print('Enter a pair:')
    a = int(input())
    b = int(input())

    if a == 0 and b == 0:
        break
    if b != 0 and a % b == 0:
        count += 1

print("Nums of pairs::", count)