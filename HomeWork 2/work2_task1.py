print("Какие два слова передал первой радиограммой Александр Попов?")

word1 = input("Первое слово: ")
word2 = input("Второе слово: ")

if word1.strip().lower() == "генрих" and word2.strip().lower() == "герц":
    print("Верно")
else:
    print("Неверно")