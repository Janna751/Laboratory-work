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