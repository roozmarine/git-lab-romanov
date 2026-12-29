# var 32

# 1
m = int(input('Enter m: '))
n = int(input('Enter n: '))
word = str(input('Enter a word: '))
print(word[(m-1):n])

# 2
word = str(input('Enter a word: '))
count = 0

for i in range(len(word) - 1):
    if word[i] == word[i + 1]:
        count += 1

print(f'Number of pairs: {count}')

# 3
word = str(input('Enter a word: '))
print(word.index('e'))
print(word.rindex('e'))

# 4
word = str(input('Enter a word: '))
word = word.replace(' ', '')
word_opposite = word[::-1]
if word == word_opposite:
    print('This word is a palindrome')
else:
    print("This word isn't a palindrome")