with open('input.txt', 'r', encoding='utf-8') as f:
    s = f.read()

res = s.upper()

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(res)
