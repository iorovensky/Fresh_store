import Paint as pt
import tkinter as tk

password = int(input("Пароль: "))

if password == 888:
    print("Добро пожаловать в freshOS")
    app = input("Ведите приложение для запуска: ")
else:
    print("Система заблокирована!!!")
if app == "paint":
    print("Идёт запуск paint.py")
    root = tk.Tk()
    root.geometry("900x600")
    pt.Paint(root)
    root.mainloop()

else:
    print("Пока тут ничего нет!!! ")