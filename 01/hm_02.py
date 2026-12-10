# Створіть програму, яка перевіряє дані реєстрації.
# Користувач 4-ма окремими функціями input() вводить 4 значення:
# ім'я користувача, електронна адреса, вік та пароль.
# Наприклад:
# username = "student_01"
# email = "student@example.com"
# age = 20
# password = "Python123"
#
# При перевірці даних треба застосовувати наступні правила:
# ім'я користувача містить щонайменше 5 символів, не може починатись з числа і не має пробілів;
# електронна адреса обов'язково містить 1 символ @;
# вік може бути тільки з цифр і не менший за 16;
# пароль має щонайменше 8 символів, не може містити пробіли і не може складатись з одного й того ж символа;
# Програма повинна вивести загальний результат валідації (валідні данні чи ні) та
# окремо пояснити кожну невдалу перевірку (що саме не так саме у цьому значенні).


username = input("Введите имя пользователя: ")
email = input("Введите электронную почту: ")
age = input("Введите возраст: ")
password = input("Введите пароль: ")


def validate_username(username):
    if len(username) < 5:
        print("Ошибка username: должно быть минимум 5 символов.")
        return False

    if username[0].isdigit():
        print("Ошибка username: не может начинаться с цифры.")
        return False

    if " " in username:
        print("Ошибка username: не должно содержать пробелы.")
        return False

    return True


def validate_email(email):
    if email.count("@") != 1:
        print("Ошибка email: должен содержать ровно один символ @.")
        return False

    return True


def validate_age(age):
    if not age.isdigit():
        print("Ошибка age: возраст должен состоять только из цифр.")
        return False

    if int(age) < 16:
        print("Ошибка age: возраст должен быть не меньше 16 лет.")
        return False

    return True


def validate_password(password):
    if len(password) < 8:
        print("Ошибка password: должно быть минимум 8 символов.")
        return False

    if " " in password:
        print("Ошибка password: не должен содержать пробелы.")
        return False

    if len(set(password)) == 1:
        print("Ошибка password: не может состоять из одного и того же символа.")
        return False

    return True


print("\n--- Результаты проверки ---")

username_valid = validate_username(username)
email_valid = validate_email(email)
age_valid = validate_age(age)
password_valid = validate_password(password)

if all([username_valid, email_valid, age_valid, password_valid]):
    print("\nРегистрация прошла успешно! Все данные корректны.")
else:
    print("\nРегистрация не прошла! Обнаружены ошибки.")
