data = input().split()
n = float(data[0])
k = float(data[1])
r = float(data[2])
day = 1
while n < r:
    n = n + n * (k / 100)
    day += 1
print(day)
