a, b = map(int, input().split("x"))

d = (a ** 2 + b ** 2) ** 0.5

if d <= 13:
    print("Да")
else:
    print("Нет")