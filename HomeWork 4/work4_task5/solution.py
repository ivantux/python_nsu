try:
    with open('input.txt', 'r', encoding='utf-8') as f:
        lines = f.readlines()
    a = int(lines[0].strip())
    b = int(lines[1].strip())
    c = int(lines[2].strip())
    res = a / b + c
    ans = str(res)
except ValueError:
    ans = 'data error'
except ZeroDivisionError:
    ans = 'division by zero'

with open('output.txt', 'w', encoding='utf-8') as f:
    f.write(ans)
