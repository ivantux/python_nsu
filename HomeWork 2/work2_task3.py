answer = input("Вы поедете на бал?\n")

if answer.strip().lower() != "нет" and answer.strip().lower() != "да":
    print("Верно")
else:
    print("Неверно")

