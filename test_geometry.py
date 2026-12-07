import math
import unittest

from geometry import Circle, Rectangle, Square, Triangle


class CircleTestCase(unittest.TestCase):
    def test_area_standard(self):
        self.assertAlmostEqual(Circle.area(3), math.pi * 9)

    def test_area_float(self):
        self.assertAlmostEqual(Circle.area(2.5), math.pi * 6.25)

    def test_area_large(self):
        self.assertAlmostEqual(Circle.area(1000), math.pi * 1_000_000)

    def test_area_small(self):
        self.assertAlmostEqual(Circle.area(1e-4), math.pi * 1e-8)

    def test_area_zero_raises(self):
        with self.assertRaises(ValueError):
            Circle.area(0)

    def test_area_negative_raises(self):
        with self.assertRaises(ValueError):
            Circle.area(-3)

    def test_area_non_finite_raises(self):
        for bad in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(r=bad), self.assertRaises(ValueError):
                Circle.area(bad)

    def test_area_invalid_type_raises(self):
        for bad in ("3", None, True, False, [3]):
            with self.subTest(r=bad), self.assertRaises(TypeError):
                Circle.area(bad)

    def test_perimeter_standard(self):
        self.assertAlmostEqual(Circle.perimeter(3), 2 * math.pi * 3)

    def test_perimeter_float(self):
        self.assertAlmostEqual(Circle.perimeter(2.5), 2 * math.pi * 2.5)

    def test_perimeter_large(self):
        self.assertAlmostEqual(Circle.perimeter(1000), 2 * math.pi * 1000)

    def test_perimeter_zero_raises(self):
        with self.assertRaises(ValueError):
            Circle.perimeter(0)

    def test_perimeter_negative_raises(self):
        with self.assertRaises(ValueError):
            Circle.perimeter(-2.5)

    def test_perimeter_non_finite_raises(self):
        for bad in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(r=bad), self.assertRaises(ValueError):
                Circle.perimeter(bad)

    def test_perimeter_invalid_type_raises(self):
        for bad in ("3", None, True, False, [3]):
            with self.subTest(r=bad), self.assertRaises(TypeError):
                Circle.perimeter(bad)


class RectangleTestCase(unittest.TestCase):
    def test_area_square(self):
        self.assertEqual(Rectangle.area(10, 10), 100)

    def test_area_standard(self):
        self.assertEqual(Rectangle.area(3, 7), 21)

    def test_area_float(self):
        self.assertAlmostEqual(Rectangle.area(2.5, 4.2), 10.5)

    def test_area_zero_raises(self):
        for a, b in ((0, 5), (5, 0), (0, 0)):
            with self.subTest(a=a, b=b), self.assertRaises(ValueError):
                Rectangle.area(a, b)

    def test_area_negative_raises(self):
        for a, b in ((-3, 7), (3, -7), (-3, -7)):
            with self.subTest(a=a, b=b), self.assertRaises(ValueError):
                Rectangle.area(a, b)

    def test_area_non_finite_raises(self):
        for a, b in (
            (float("nan"), 4),
            (4, float("nan")),
            (float("inf"), 4),
            (4, float("-inf")),
        ):
            with self.subTest(a=a, b=b), self.assertRaises(ValueError):
                Rectangle.area(a, b)

    def test_area_invalid_type_raises(self):
        for a, b in (("3", 4), (3, "4"), (None, 4), (3, None), (True, 4), (3, False)):
            with self.subTest(a=a, b=b), self.assertRaises(TypeError):
                Rectangle.area(a, b)

    def test_perimeter_standard(self):
        self.assertEqual(Rectangle.perimeter(3, 7), 20)

    def test_perimeter_square(self):
        self.assertEqual(Rectangle.perimeter(5, 5), 20)

    def test_perimeter_float(self):
        self.assertAlmostEqual(Rectangle.perimeter(1.5, 2.5), 8.0)

    def test_perimeter_zero_raises(self):
        for a, b in ((0, 5), (5, 0), (0, 0)):
            with self.subTest(a=a, b=b), self.assertRaises(ValueError):
                Rectangle.perimeter(a, b)

    def test_perimeter_negative_raises(self):
        for a, b in ((-3, 7), (3, -7), (-3, -7)):
            with self.subTest(a=a, b=b), self.assertRaises(ValueError):
                Rectangle.perimeter(a, b)

    def test_perimeter_non_finite_raises(self):
        for a, b in (
            (float("nan"), 4),
            (4, float("inf")),
            (float("-inf"), 4),
        ):
            with self.subTest(a=a, b=b), self.assertRaises(ValueError):
                Rectangle.perimeter(a, b)

    def test_perimeter_invalid_type_raises(self):
        for a, b in (("3", 4), (3, "4"), (None, 4), (3, None), (True, 4), (3, False)):
            with self.subTest(a=a, b=b), self.assertRaises(TypeError):
                Rectangle.perimeter(a, b)


class SquareTestCase(unittest.TestCase):
    def test_area_standard(self):
        self.assertEqual(Square.area(5), 25)

    def test_area_float(self):
        self.assertAlmostEqual(Square.area(2.5), 6.25)

    def test_area_zero_raises(self):
        with self.assertRaises(ValueError):
            Square.area(0)

    def test_area_negative_raises(self):
        with self.assertRaises(ValueError):
            Square.area(-5)

    def test_area_non_finite_raises(self):
        for bad in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(a=bad), self.assertRaises(ValueError):
                Square.area(bad)

    def test_area_invalid_type_raises(self):
        for bad in ("5", None, True, False, [5]):
            with self.subTest(a=bad), self.assertRaises(TypeError):
                Square.area(bad)

    def test_perimeter_standard(self):
        self.assertEqual(Square.perimeter(5), 20)

    def test_perimeter_float(self):
        self.assertAlmostEqual(Square.perimeter(2.5), 10.0)

    def test_perimeter_zero_raises(self):
        with self.assertRaises(ValueError):
            Square.perimeter(0)

    def test_perimeter_negative_raises(self):
        with self.assertRaises(ValueError):
            Square.perimeter(-5)

    def test_perimeter_non_finite_raises(self):
        for bad in (float("nan"), float("inf"), float("-inf")):
            with self.subTest(a=bad), self.assertRaises(ValueError):
                Square.perimeter(bad)

    def test_perimeter_invalid_type_raises(self):
        for bad in ("5", None, True, False, [5]):
            with self.subTest(a=bad), self.assertRaises(TypeError):
                Square.perimeter(bad)


class TriangleTestCase(unittest.TestCase):
    def test_area_standard(self):
        self.assertEqual(Triangle.area(10, 5), 25.0)

    def test_area_float(self):
        self.assertAlmostEqual(Triangle.area(3.5, 2.0), 3.5)

    def test_area_zero_raises(self):
        for a, h in ((0, 5), (10, 0), (0, 0)):
            with self.subTest(a=a, h=h), self.assertRaises(ValueError):
                Triangle.area(a, h)

    def test_area_negative_raises(self):
        for a, h in ((-10, 5), (10, -5), (-10, -5)):
            with self.subTest(a=a, h=h), self.assertRaises(ValueError):
                Triangle.area(a, h)

    def test_area_non_finite_raises(self):
        for a, h in (
            (float("nan"), 5),
            (10, float("nan")),
            (float("inf"), 5),
            (10, float("-inf")),
        ):
            with self.subTest(a=a, h=h), self.assertRaises(ValueError):
                Triangle.area(a, h)

    def test_area_invalid_type_raises(self):
        for a, h in (("10", 5), (10, "5"), (None, 5), (10, None), (True, 5), (10, False)):
            with self.subTest(a=a, h=h), self.assertRaises(TypeError):
                Triangle.area(a, h)

    def test_perimeter_right_triangle(self):
        self.assertEqual(Triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_equilateral(self):
        self.assertEqual(Triangle.perimeter(6, 6, 6), 18)

    def test_perimeter_isosceles(self):
        self.assertEqual(Triangle.perimeter(5, 5, 6), 16)

    def test_perimeter_float(self):
        self.assertAlmostEqual(Triangle.perimeter(1.5, 2.5, 3.0), 7.0)

    def test_perimeter_large(self):
        self.assertEqual(Triangle.perimeter(10**9, 10**9, 10**9), 3 * 10**9)

    def test_perimeter_zero_side_raises(self):
        for sides in ((0, 0, 0), (0, 4, 5), (3, 0, 5), (3, 4, 0)):
            with self.subTest(sides=sides), self.assertRaises(ValueError):
                Triangle.perimeter(*sides)

    def test_perimeter_negative_side_raises(self):
        for sides in ((-3, 4, 5), (3, -4, 5), (3, 4, -5), (-3, -4, -5)):
            with self.subTest(sides=sides), self.assertRaises(ValueError):
                Triangle.perimeter(*sides)

    def test_perimeter_degenerate_triangle_raises(self):
        for sides in (
            (1, 2, 3),
            (1, 3, 2),
            (3, 1, 2),
            (1.25, 2.75, 4.0),
        ):
            with self.subTest(sides=sides), self.assertRaises(ValueError):
                Triangle.perimeter(*sides)

    def test_perimeter_impossible_triangle_raises(self):
        for sides in (
            (1, 2, 10),
            (1, 10, 2),
            (10, 1, 2),
            (1.5, 2.0, 5.0),
        ):
            with self.subTest(sides=sides), self.assertRaises(ValueError):
                Triangle.perimeter(*sides)

    def test_perimeter_non_finite_raises(self):
        for sides in (
            (float("nan"), 4, 5),
            (3, float("inf"), 5),
            (3, 4, float("-inf")),
        ):
            with self.subTest(sides=sides), self.assertRaises(ValueError):
                Triangle.perimeter(*sides)

    def test_perimeter_invalid_type_raises(self):
        for sides in (
            ("3", 4, 5),
            (3, "4", 5),
            (3, 4, "5"),
            (None, 4, 5),
            (True, 4, 5),
            (3, False, 5),
            (3, 4, [5]),
        ):
            with self.subTest(sides=sides), self.assertRaises(TypeError):
                Triangle.perimeter(*sides)


if __name__ == "__main__":
    unittest.main()
