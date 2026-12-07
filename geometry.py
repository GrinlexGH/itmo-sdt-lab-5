import math


def _validate_positive_number(value, name):
    """!Validates that a geometric measurement is a finite positive number.

    @param value Value to validate
    @param name Parameter name used in error messages

    @raises TypeError If value is not an int or float (or is a bool)
    @raises ValueError If value is not finite or is less than or equal to zero
    """
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a real number (int or float)")
    if not math.isfinite(value):
        raise ValueError(f"{name} must be a finite number")
    if value <= 0:
        raise ValueError(f"{name} must be greater than zero")


class Circle:
    """!Provides geometric calculations for a circle."""

    @staticmethod
    def area(r):
        """!Calculates the area of a circle.

        @param r Radius of the circle (must be a finite positive number)

        @return Area of the circle (pi * r^2)
        @raises TypeError If r is not a real number
        @raises ValueError If r is not finite or r <= 0
        """
        _validate_positive_number(r, "r")
        return math.pi * r * r

    @staticmethod
    def perimeter(r):
        """!Calculates the perimeter of a circle.

        @param r Radius of the circle (must be a finite positive number)

        @return Perimeter of the circle (2 * pi * r)
        @raises TypeError If r is not a real number
        @raises ValueError If r is not finite or r <= 0
        """
        _validate_positive_number(r, "r")
        return 2 * math.pi * r


class Rectangle:
    """!Provides geometric calculations for a rectangle."""

    @staticmethod
    def area(a, b):
        """!Calculates the area of a rectangle.

        @param a Length of one side (must be a finite positive number)
        @param b Length of the adjacent side (must be a finite positive number)

        @return Area of the rectangle (a * b)
        @raises TypeError If a or b is not a real number
        @raises ValueError If a or b is not finite or <= 0
        """
        _validate_positive_number(a, "a")
        _validate_positive_number(b, "b")
        return a * b

    @staticmethod
    def perimeter(a, b):
        """!Calculates the perimeter of a rectangle.

        @param a Length of one side (must be a finite positive number)
        @param b Length of the adjacent side (must be a finite positive number)

        @return Perimeter of the rectangle (2 * (a + b))
        @raises TypeError If a or b is not a real number
        @raises ValueError If a or b is not finite or <= 0
        """
        _validate_positive_number(a, "a")
        _validate_positive_number(b, "b")
        return 2 * (a + b)


class Square:
    """!Provides geometric calculations for a square."""

    @staticmethod
    def area(a):
        """!Calculates the area of a square.

        @param a Side length of the square (must be a finite positive number)

        @return Area of the square (a^2)
        @raises TypeError If a is not a real number
        @raises ValueError If a is not finite or a <= 0
        """
        _validate_positive_number(a, "a")
        return a * a

    @staticmethod
    def perimeter(a):
        """!Calculates the perimeter of a square.

        @param a Side length of the square (must be a finite positive number)

        @return Perimeter of the square (4 * a)
        @raises TypeError If a is not a real number
        @raises ValueError If a is not finite or a <= 0
        """
        _validate_positive_number(a, "a")
        return 4 * a


class Triangle:
    """!Provides geometric calculations for a triangle."""

    @staticmethod
    def area(a, h):
        """!Calculates the area of a triangle.

        @param a Base length of the triangle (must be a finite positive number)
        @param h Height of the triangle (must be a finite positive number)

        @return Area of the triangle (a * h / 2)
        @raises TypeError If a or h is not a real number
        @raises ValueError If a or h is not finite or <= 0
        """
        _validate_positive_number(a, "a")
        _validate_positive_number(h, "h")
        return a * h / 2

    @staticmethod
    def perimeter(a, b, c):
        """!Calculates the perimeter of a triangle.

        @param a Length of the first side (must be a finite positive number)
        @param b Length of the second side (must be a finite positive number)
        @param c Length of the third side (must be a finite positive number)

        @return Perimeter of the triangle (a + b + c)
        @raises TypeError If any side is not a real number
        @raises ValueError If any side is not finite, <= 0, or sides violate the triangle inequality
        """
        _validate_positive_number(a, "a")
        _validate_positive_number(b, "b")
        _validate_positive_number(c, "c")
        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError("Triangle with the given sides does not exist")
        return a + b + c
