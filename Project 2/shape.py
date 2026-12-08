import math

# ============================================
# Parent Class: Shape
# ============================================
class Shape:
    def __init__(self, name):
        self.name = name

    def area(self):
        pass

    def perimeter(self):
        pass

    def draw(self):
        pass

    def display(self):
        print(f"\n--- {self.name} ---")
        print(f"Area: {self.area():.2f}")
        print(f"Perimeter: {self.perimeter():.2f}")
        self.draw()


# ============================================
# Child 1: Rectangle
# ============================================
class Rectangle(Shape):
    def __init__(self, width, height):
        super().__init__("Rectangle")
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def draw(self):
        for i in range(self.height):
            print("* " * self.width)


# ============================================
# Child 2: Circle
# ============================================
class Circle(Shape):
    def __init__(self, radius):
        super().__init__("Circle")
        self.radius = radius

    def area(self):
        return math.pi * self.radius ** 2

    def perimeter(self):
        return 2 * math.pi * self.radius

    def draw(self):
        r = self.radius
        size = int(r * 2) + 1

        for i in range(size):
            for j in range(size):
                dx = i - size // 2
                dy = j - size // 2

                if abs(math.sqrt(dx * dx + dy * dy) - r) < 0.5:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print()


# ============================================
# Child 3: Triangle
# ============================================
class Triangle(Shape):
    def __init__(self, side):
        super().__init__("Triangle")
        self.side = side

    def area(self):
        return (math.sqrt(3) / 4) * self.side ** 2

    def perimeter(self):
        return 3 * self.side

    def draw(self):
        n = int(self.side)

        for i in range(n):
            for j in range(n - i - 1):
                print(" ", end=" ")

            for j in range(2 * i + 1):
                print("*", end=" ")

            print()


# ============================================
# Get Positive Number
# ============================================
def get_positive_number(prompt):
    while True:
        user_input = input(prompt).strip()

        if user_input.lower() == "q":
            return None

        try:
            num = float(user_input)

            if not math.isfinite(num):
                print("Please enter a valid number!")
                continue

            if num <= 0:
                print("Number must be positive!")
                continue

            return num

        except ValueError:
            print("Please enter a valid positive number!")


# ============================================
# Main Program
# ============================================
def main():
    print("=== Shape Drawer ===")
    print("1. Rectangle")
    print("2. Circle")
    print("3. Triangle")
    print("q. Quit")

    while True:
        choice = input("\nChoose a shape (1/2/3/q): ").strip()

        if choice.lower() == "q":
            print("Goodbye!")
            break

        if choice == "1":
            w = get_positive_number("Enter width (or 'q'): ")
            if w is None:
                break

            h = get_positive_number("Enter height (or 'q'): ")
            if h is None:
                break

            shape = Rectangle(int(w), int(h))
            shape.display()

        elif choice == "2":
            r = get_positive_number("Enter radius (or 'q'): ")
            if r is None:
                break

            shape = Circle(r)
            shape.display()

        elif choice == "3":
            s = get_positive_number("Enter side (or 'q'): ")
            if s is None:
                break

            shape = Triangle(s)
            shape.display()

        else:
            print("Invalid choice!")


main()
