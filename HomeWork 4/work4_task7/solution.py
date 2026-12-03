with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

res = []
for line in lines:
    if line.strip() != '100':
        res.append(line)

with open('input.txt', 'w', encoding='utf-8') as f:
    f.writelines(res)
