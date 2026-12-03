with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

arr = []
for line in lines:
    s = line.strip()
    if s != '':
        arr.append(int(s))

days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
res = []
idx = 0
for d in days:
    total = 0
    for i in range(d):
        total += arr[idx]
        idx += 1
    avg = total / d
    res.append(str(avg) + '\n')

with open('output.txt', 'w', encoding='utf-8') as f:
    f.writelines(res)
