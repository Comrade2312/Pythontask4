n = int(input("Номер места "))
if n <= 54 and n > 0:
    if n <= 36 and n > 0:
        if n % 2 == 1:
            print("Нижнее место")
        elif n % 2 == 0:
            print("Верхнее место")
    if n > 36 and n < 55:
        if n % 2 == 1:
            print("Бокове место снизу")
        elif n % 2 == 0:
            print("Бокое место сверху")
else:
    print("Такого места не существует")