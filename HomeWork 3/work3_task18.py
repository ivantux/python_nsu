x = int(input())
count = 0
for i in range(1, int(x ** 0.5) + 1):
    for j in range(i, int(x ** 0.5) + 1):
        if i * i + j * j == x:
            count += 1
print(count)
