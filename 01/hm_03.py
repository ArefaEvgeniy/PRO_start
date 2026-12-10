# Запитайте у користувача висоту h та ширину w і виведіть
# прямокутник із символів * розміром h * w.
#
# Наприклад, для висоти 3 і ширини 5:
# *****
# *****
# *****
# (Додаткове завдання) по цим даним виведіть ще 3 фігури:
# 1) Прямокутний трикутник
# *
# **
# ***
# ****
# *****
# 2) Перевернутий трикутник
# *****
# ****
# ***
# **
# *
# 3) Квадрат із порожниною всередині
# *****
# *   *
# *   *
# *   *
# *****

height = int(input("Введіть висоту: "))
width = int(input("Введіть ширину: "))
if height <= 0 or width <= 0:
    print("Розміри повинні бути більшими за нуль.")
else:
    print("Прямокутник:")
    for row in range(height):
        for column in range(width):
            print("*", end="")
        print()
    print("Прямокутний трикутник:")
    for row in range(1, height + 1):
        for column in range(row):
            print("*", end="")
        print()
    print("Перевернутий трикутник:")
    for row in range(height, 0, -1):
        for column in range(row):
            print("*", end="")
        print()
    print("Квадрат із порожниною всередині:")
    # Для квадрата сторона дорівнює введеній висоті.
    for row in range(height):
        for column in range(height):
            if row == 0 or row == height - 1:
                print("*", end="")
            elif column == 0 or column == height - 1:
                print("*", end="")
            else:
                print(" ", end="")
        print()
