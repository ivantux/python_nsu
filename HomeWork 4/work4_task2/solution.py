with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

res = []
for line in lines:
    if line.startswith('A'):
        res.append(line)

with open('output.txt', 'w', encoding='utf-8') as f:
    f.writelines(res)
