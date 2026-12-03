name = input("Здравствуйте! Как Вас зовут? ")
print("Очень приятно, " + name + "! Меня зовут Марк.")

age = int(input("Сколько Вам лет? "))
mark_age = 78

if age < mark_age:
    diff = mark_age - age
    print("Да, " + name + ", я старше Вас на " + str(diff) + " лет.")
elif age > mark_age:
    diff = age - mark_age
    print("Да, " + name + ", Вы старше меня на " + str(diff) + " лет.")
else:
    print("Да, " + name + ", мы с Вами ровесники.")

ans = input("Вам нравится программировать? ")
if ans == "да" or ans == "Да":
    print("Превосходно! Уверен, у Вас получится написать множество полезных и хороших программ.")
else:
    print("Жаль. Я думал, Вы сможете написать интересную программу для меня.")