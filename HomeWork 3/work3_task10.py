prev = float(input())
count = 0
while True:
    cur = float(input())
    if cur == 0:
        break
    if cur < prev:
        count += 1
    prev = cur
print(count)
