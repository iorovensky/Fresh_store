total = 0
while True:
    s = input("Введите число или слово стоп: ")
    if s == 'стоп':
        break
    total += int(s)
print("Сумма: " + str(total))
    
