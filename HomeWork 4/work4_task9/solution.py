import os

with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

res = []
for i in range(len(lines)):
    if (i + 1) % 2 == 0:
        res.append(lines[i])

os.makedirs('simple', exist_ok=True)
with open('simple/output.txt', 'w', encoding='utf-8') as f:
    f.writelines(res)
