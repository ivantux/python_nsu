with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

try:
    n = int(lines[0].strip())
    count = 0
    for line in lines[1:]:
        if line.strip() != '':
            count += 1
    if count == n:
        ans = 'YES'
    else:
        ans = 'NO'
except ValueError:
    ans = 'ERROR'

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(ans)
