s = input().split()
n = int(s[0])
k = int(s[1])
m = int(s[2])

d1 = abs(m - k) - 1
d2 = n - abs(m - k) - 1

if d1 < d2:
    print(d1)
else:
    print(d2)