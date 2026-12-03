s = input().split()
a = int(s[0])
b = int(s[1])
c = int(s[2])

ans = a
if b > ans:
    ans = b
if c > ans:
    ans = c

print(ans)