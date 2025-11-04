# 1 - misol
res = [x**2 for x in range(1, 11)]
print(res)

# 2 - misol
res = [x for x in range(1, 21) if x % 2 == 0]
print(res)

# 3 - misol
res = [x for x in range(10, 31) if x % 2 != 0]
print(res)

# 4 - misol
matn = ["apple", "banana", "pear"]
res = [len(soz) for soz in matn]
print(res)

# 5 - misol
word = "So'z"
for word in word:
    print(word)

# 6 - misol
res = [x ** 3 for x in range(1, 6)]
print(res)

# 7 - misol
animals = ["dog", "cat", "mosue"]
res = [hayvon[0] for hayvon in animals]
print(res)

# 8 - misol
roy = [-5, 3, -1, 0, 7, -2]
res = [x for x in roy if x > 0]
print(res)

# 9 - misol
roy = range(1, 11)
res = ["juft" if x % 2 == 0 else "toq" for x in roy]
print(res)

# 10 - misol
roy = [4, 9, 16, 25]
res = [x ** 0.5 for x in roy]
print(res)
