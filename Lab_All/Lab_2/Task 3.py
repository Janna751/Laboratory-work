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
