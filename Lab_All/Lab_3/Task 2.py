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