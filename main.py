#Завдання 1
a = 5
b = 4

area = a * b

print(f"Площа прямокутника зі сторонами {a} та {b} дорівнює {area}")
assert area == 20, "Площа для a = 5 і b = 4 повинна бути 20"



#Завдання 2
year = int(input("Введіть рік: "))

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print(f"{year} є високосним")
else:
    print(f"{year} не є високосним")


#Завдання 3
number = int(input("Введіть число для таблиці множення: "))

for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")



#Завдання 4
number = 1
total = 0

while number <= 50:
    if number % 2 == 0:
        number += 1
        continue
    total += number
    number += 1

print(f"Сума непарних чисел від 1 до 50: {total}")


