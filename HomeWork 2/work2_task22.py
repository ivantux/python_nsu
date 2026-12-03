n, k, m = map(int, input().split(' '))

if n <= k:
    ans = 2 * m
elif (2 * n) % k == 0:
    ans = (2 * n // k) * m
else:
    ans = (2 * n // k + 1) * m

print(ans)