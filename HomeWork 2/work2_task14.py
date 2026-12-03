n = int(input())

g = n // (17 * 29)
rem = n % (17 * 29)
s = rem // 29
k = rem % 29

if g > 0:
    print(g, "галлеонов")
if s > 0:
    print(s, "сиклей")
if k > 0:
    print(k, "кнатов")