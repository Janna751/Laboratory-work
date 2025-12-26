# Задание 1
def read_all(example):
    with open(example, 'r') as file:
        content = file.read()
        print(content)

def read_lines(example):
    with open(example, 'r') as file:
        line_num = 1
        for line in file:
            print(f"{line_num}: {line}", end="")
            line_num += 1

r = int(input("Выберите режим чтения (всего файла - 1; построчно - 2): "))
if r == 1:
    read_all('example.txt')
elif r == 2:
    read_lines('example.txt')
else:
    print("Неверный выбор. Введите 1 или 2.")


# Задание 2
def write_text(filename):
    with open(filename, "w") as f:
        f.write(text1 + "\n")
def append_text(filename):
    with open(filename, "a") as f:
        f.write(text2 + "\n")

def read_text(filename):
    with open(filename, "r") as f:
        return f.read()

filename = "user_input.txt"
text1 = input("Введите текст: ")
write_text(filename)

append = input("хотите добавить текст? (да/нет): ")
if append in ("Да","да"):
    text2 = input("Введите ещё текст: ")
    append_text(filename)
content = read_text(filename)
print("Содержимое файла:")
print(content)


# Задание 3
def read_all(filename):
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print(content)
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")

def read_lines(filename):
    try:
        with open(filename, 'r') as file:
            line_num = 1
            for line in file:
                print(f"{line_num}: {line}", end="")
                line_num += 1
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")


r = int(input("Выберите режим чтения: 1(весь файл) или 2(построчно): "))
if r == 1:
    read_all('example.txt')
elif r == 2:
    read_lines('example.txt')
else:
    print("Ошибка. Введите 1 или 2.")
