n = int(input())

arr = [0]

for i in range(1, 201):
    if i < 10:
        arr.append(i)
    elif i < 100:
        arr.append(i // 10)
        arr.append(i % 10)
    else:
        arr.append(i // 100)
        arr.append((i // 10) % 10)
        arr.append(i % 10)

print(arr[n - 1])