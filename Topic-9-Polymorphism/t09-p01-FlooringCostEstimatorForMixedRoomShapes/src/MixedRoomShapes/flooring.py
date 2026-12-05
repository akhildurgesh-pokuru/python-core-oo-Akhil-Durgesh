
import math


class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement area()")


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return float(self.length * self.width)


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return (self.base * self.height) / 2


def estimate_cost(shapes, rate_per_sqm):
    areas = [shape.area() for shape in shapes]

    total_area = sum(areas)
    cost = total_area * rate_per_sqm

    print("areas =", [round(a, 2) for a in areas])
    print("total_area =", round(total_area, 2))
    print("cost =", round(cost, 2))


# Main Program
shapes = [
    Rectangle(5, 4),
    Circle(2),
    Triangle(base=6, height=3)
]

estimate_cost(shapes, rate_per_sqm=50)
