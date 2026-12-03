while True:
    n = int(input("Введите число: "))
    k = int(n ** 0.5)
    if k * k == n:
        print("Число является полным квадратом")
        break
    else:
        print("Число не является полным квадратом")