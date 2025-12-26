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