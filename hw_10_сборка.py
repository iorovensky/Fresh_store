import random

print("=" * 51)
print("||" + " " * 10 + "УГАДАЙ ЧИСЛО ПЕРЕСБОРКА 3.2" + " " * 10 + "||")
print("=" * 51)
print("\nДобро пожаловать в улучшенную версию классической игры!")

print("\nДоступные режимы игры:")
print("-" * 30)
print("1. Одиночная игра против компьютера")
print("   (Компьютер загадывает число от 1 до 100)")
print("2. Парная игра с другом")
print("   (Один игрок загадывает, второй угадывает)")
print("3. Выход из программы")
print("-" * 30)

while True:
    choice = input("\nВведите номер выбранного режима (1-3): ")

    if choice != "1" and choice != "2" and choice != "3":
        print("\nОшибка: нужно ввести 1, 2 или 3!")
        print("Пожалуйста, попробуйте еще раз.")
        continue

    if choice == "1":
        print("\n=== Одиночный режим ===")
        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = None

        limit_choice = input("Установить лимит попыток? (да/нет): ").lower()
        if limit_choice == "да":
            max_attempts = int(input("Введите максимальное количество попыток: "))

        print("Компьютер загадал число от 1 до 100. Попробуйте угадать!")
        while True:
            guess = int(input("Ваша догадка: "))
            attempts += 1

            if guess < secret_number:
                print("Загаданное число БОЛЬШЕ!")
            elif guess > secret_number:
                print("Загаданное число МЕНЬШЕ!")
            else:
                print(f"Поздравляем! Вы угадали за {attempts} попыток!")
                break
            if max_attempts and attempts >= max_attempts:
                print(f"Попытки закончились! Загаданное число было {secret_number}.")
                break

    elif choice == "2":
        print("\n=== Парный режим ===")
        print("Игрок 1 загадывает число, Игрок 2 угадывает")
        secret_number = int(input("Игрок 1, введите число от 1 до 100: "))
        attempts = 0
        max_attempts = None

        limit_choice = input("Установить лимит попыток? (да/нет): ").lower()
        if limit_choice == "да":
            max_attempts = int(input("Введите максимальное количество попыток: "))

        print("Игрок 2, начинайте угадывать!")

        while True:
            guess = int(input("Ваша догадка: "))
            attempts += 1

            if guess < secret_number:
                print("Загаданное число БОЛЬШЕ!")
            elif guess > secret_number:
                print("Загаданное число МЕНЬШЕ!")
            else:
                print(f"Игрок 2 угадал число за {attempts} попыток!")
                break
            if max_attempts and attempts >= max_attempts:
                print(f"Попытки закончились! Загаданное число было {secret_number}.")
                break

    elif choice == "3":
        print("До свидания! Игра есть по сылке ----")