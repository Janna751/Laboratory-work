class Circle:
    def __init__(self, radius):
        self.radius = radius

    def get_radius(self):
        return self.radius

    def set_radius(self, new_radius):
        self.radius = new_radius


circle = Circle("90")
print(circle.get_radius())

r2 = float(input("Введите новый радиус: "))
circle.set_radius(r2)
print("Новый радиус:", circle.get_radius())
