s = input()
arr = s.split(':')
a = int(arr[0])
b = int(arr[1])

if a > b:
    print(1)
elif b > a:
    print(2)
else:
    print(0)