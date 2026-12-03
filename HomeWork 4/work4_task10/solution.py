with open('input.txt', 'r', encoding='utf-8') as f:
    lines = f.readlines()

days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]

cur_date = lines[0].strip().split('.')
cur_d = int(cur_date[0])
cur_m = int(cur_date[1])
cur_days = sum(days_in_month[:cur_m - 1]) + cur_d

n = int(lines[1].strip())
res = []

for i in range(2, 2 + n):
    parts = lines[i].strip().split()
    cell = parts[0]
    date_parts = parts[1].split('.')
    d = int(date_parts[0])
    m = int(date_parts[1])
    total_days = sum(days_in_month[:m - 1]) + d
    if cur_days - total_days > 3:
        res.append(cell + '\n')

with open('output.txt', 'w', encoding='utf-8') as f:
    f.writelines(res)
