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