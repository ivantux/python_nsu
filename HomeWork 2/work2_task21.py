s = input().split(' ')

x1 = ord(s[0][0]) - ord('a') + 1
y1 = int(s[0][1])

x2 = ord(s[1][0]) - ord('a') + 1
y2 = int(s[1][1])

dx = abs(x1 - x2)
dy = abs(y1 - y2)

if (dx == 1 and dy == 2) or (dx == 2 and dy == 1):
    print("верно")
else:
    print("ошибка")