class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return Vector(self.x * other.x, self.y * other.y)

    def __truediv__(self, other):
        if other.x == 0 or other.y == 0:
            raise ZeroDivisionError("Vector bo'lishi mumkin emas")
        return Vector(self.x / other.x, self.y / other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y

    def __ne__(self, other):
        return not self == other

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, vector):
        return Point(self.x + vector.x, self.y + vector.y)

    def __sub__(self, vector):
        return Point(self.x - vector.x, self.y - vector.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

class Shape:
    def __init__(self, color):
        self.color = color

    def __str__(self):
        return self.color

class Circle(Shape):
    def __init__(self, color, radius):
        super().__init__(color)
        self.radius = radius

    def __str__(self):
        return f"Circle {super().__str__()} {self.radius}"

    def __lt__(self, other):
        return self.radius < other.radius

    def __le__(self, other):
        return self.radius <= other.radius

    def __gt__(self, other):
        return self.radius > other.radius

    def __ge__(self, other):
        return self.radius >= other.radius

class Rectangle(Shape):
    def __init__(self, color, width, height):
        super().__init__(color)
        self.width = width
        self.height = height

    def __str__(self):
        return f"Rectangle {super().__str__()} {self.width}x{self.height}"

    def __eq__(self, other):
        return self.width == other.width and self.height == other.height

    def __ne__(self, other):
        return not self == other

v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2
print(v3)
p1 = Point(1, 2)
p2 = p1 + v1
print(p2)
c1 = Circle("red", 5)
c2 = Circle("blue", 3)
print(c1 < c2)
r1 = Rectangle("green", 4, 5)
r2 = Rectangle("green", 4, 5)
print(r1 == r2)