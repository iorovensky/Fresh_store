password = int(input("Пароль: "))

if password == 888:
    print("Добро пожаловать в freshOS")
    app = input("Ведите приложение для запуска: ")
else:
    print("Система заблокирована!!!")
if app == "paint":
    print("Идёт запуск paint.py")
else:
    print("Пока тут ничего нет!!! ")