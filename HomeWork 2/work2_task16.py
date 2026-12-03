s = input()

if len(s) != 4:
    print("ERROR")
elif len(set(s)) != 4:
    print("ERROR")
elif 1900 <= int(s) <= 2050:
    print("ERROR")
else:
    print("OK")