ans = 0
while True:
    n = int(input())
    if n == -1:
        break
    if n > ans:
        ans = n
print(ans)
