# Використовуючи бібліотеку aiohttp, створіть асинхронну функцію
# fetch_content(url: str), яка виконує HTTP-запит до вказаного URL, чекає за
# допомогою await вміст сторінки і повертає статус сторінкі resp.status.
# Створіть асинхронну функцію fetch_all(urls: list), яка приймає список URL і
# завантажує вміст усіх сторінок паралельно. Використайте await та об'єднання
# кількох завдань (asyncio.gather()), щоб завантаження всіх сторінок
# виконувалося одночасно. Наприкінці функція повинна роздрокувати інформацію
# про кожен URL у вигляді:
# print(f"URL: {url}, Status: {status}")
# Обробіть можливі помилки запитів, щоб у разі проблеми з підключенням функція
# повертала відповідне повідомлення про помилку.
# Виклик функції fetch_all():
# asyncio.run(fetch_all([
#     "https://httpbin.org/delay/3",
#     "https://httpbin.org/delay/2",
#     "https://httpbin.org/delay/4",
#     "https://httpbin.org/wrong/",
#     "https://httpbin.org/delay/1",
#     "https://hard.rozetka.com.ua/ua/videocards/c80087/"
# ]))
