x = int(input())
for i in range(1, x + 1):
    s = 0
    for j in range(1, i + 1):
        s += j
    print(s)