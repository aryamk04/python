class Rectangle:
    def __init__(self, length, width):
        self.__length = length
        self.__width = width

    def area(self):
        return self.__length * self.__width

    def __lt__(self, other):
        return self.area() < other.area()


print("Enter details for Rectangle 1:")
l1 = float(input("Length: "))
w1 = float(input("Width : "))

print("\nEnter details for Rectangle 2:")
l2 = float(input("Length: "))
w2 = float(input("Width : "))

r1 = Rectangle(l1, w1)
r2 = Rectangle(l2, w2)

print("\nComparing areas...")
if r1 < r2:
    print("Rectangle 1 has a smaller area than Rectangle 2.")
else:
    print("Rectangle 2 has a smaller area than or equal to Rectangle 1.")
