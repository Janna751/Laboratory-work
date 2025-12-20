# Задание 1
name = input("введите имя: ")
def greet(name):
    return f"Привет, {name}!"
print(greet(name))

# Задание 2
number = int(input("введите число: "))
def square(number):
    return number ** 2
print(square(number))

# Задание 3
x = int(input("введите число: "))
y = int(input("введите число: "))
def max_of_two(x, y):
    if x > y:
        return x
    elif x == y:
        return "числа равны"
    else:
        return y
print(max_of_two(x,y))

# Задание 4
user_name = input("введите имя: ")
user_age = input("введите возраст: ")
def describe_person(name, age=30):
    return f"Имя: {name}, Возраст: {age}"
if user_age:
    print(describe_person(user_name,user_age))
else:
    print(describe_person(user_name))

# Задание 5
number = int(input("введите число: "))
def is_prime(number):
    if number < 2:
        return False
    if number == 2 or number == 3:
        return True
    if number % 2 == 0:
        return False
    for i in range(3, int(number ** 2) + 1, 2):
        if number % i == 0:
            return False
        else:
            return True
print(is_prime(number))
