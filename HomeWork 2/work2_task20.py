s = input()

a = ord(s[0]) - ord('a') + 1
b = int(s[1])

if (a + b) % 2 == 0:
    print("черный")
else:
    print("белый")