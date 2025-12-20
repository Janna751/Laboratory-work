# Задание 1
class UserAccount:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.__password = password

    def set_password(self, new_password):
        self.__password = new_password

    def check_password(self, password):
        return password == self.__password

user = UserAccount("janna", "janna@mail.ru", "12")

password = input("Пароль: ")
if not user.check_password(password):
    print("Неверно!")
else:
    print("Верно!")

    change = input("Сменить пароль? (да/нет): ")
    if change == "да":
        new = input("Новый пароль: ")
        user.set_password(new)
        print("Пароль изменён.")
    else:
        print("Оставлен как есть.")

    test = input("Проверка пароля:")
    print("OK" if user.check_password(test) else "Не подходит")



# Задание 2
class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model

    def get_info(self):
        return f"{self.make} {self.model}"

class Car(Vehicle):
    def __init__(self, make, model, fuel_type):
        super().__init__(make, model)
        self.fuel_type = fuel_type

    def get_info(self):
        return f"{self.make} {self.model}, топливо: {self.fuel_type}"


car = Car("Audi", "2000", "бензин")
print(car.get_info())

