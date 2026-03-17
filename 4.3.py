g = int(input("Введите год "))
if ((g % 4 == 0) and not(g % 100 == 0)) or (g % 400 == 0):
    print("Год високосный ")
else:
    print("Год не високосный")