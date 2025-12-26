# Задание 1
import math
from datetime import datetime

def sqrt_number():
    return math.sqrt(number)
number = float(input("Введите число для вычисления квадратного корня: "))
sqrt_n = math.sqrt(number)
print(sqrt_n)

now = datetime.now()
print("Текущая дата и время:", now.strftime('%d-%m-%Y %H:%M:%S'))


# Задание 2
import my_module
def sum_num():
    a = int(input("Введите число: "))
    b = int(input("Введите число: "))
    print(my_module.summa(a, b))
sum_num()


# Задание 3
from my_tools import my_math, text

a = float(input("Введите число a: "))
b = float(input("Введите число b: "))
print(my_math.add(a, b))

s = input("Введите слово: ")
print("Наоборот:", text.reverse(s))