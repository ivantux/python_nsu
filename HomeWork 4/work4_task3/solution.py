with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

res = ''
for line in lines:
    s = line.rstrip('\n')
    if len(s) > 0:
        res += s[0]

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(res)
