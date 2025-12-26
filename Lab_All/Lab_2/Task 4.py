user_name = input("введите имя: ")
user_age = input("введите возраст: ")
def describe_person(name, age=30):
    return f"Имя: {name}, Возраст: {age}"
if user_age:
    print(describe_person(user_name,user_age))
else:
    print(describe_person(user_name))
