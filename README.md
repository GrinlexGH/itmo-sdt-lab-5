# itmo-sdt-lab-5

A Python module for calculating the area and perimeter of basic geometric shapes (**Circle**, **Rectangle**, **Square**, and **Triangle**), covered by unit tests and automated CI via GitHub Actions.

## Features

- [x] **Circle:** `Circle.area(r)`, `Circle.perimeter(r)`
- [x] **Rectangle:** `Rectangle.area(a, b)`, `Rectangle.perimeter(a, b)`
- [x] **Square:** `Square.area(a)`, `Square.perimeter(a)`
- [x] **Triangle:** `Triangle.area(a, h)`, `Triangle.perimeter(a, b, c)` (with triangle inequality check)
- [x] Input validation (type, finiteness, positive dimensions)
- [x] Automated unit tests via GitHub Actions on `ubuntu-latest` and `windows-latest`

## Quick start

```bash
git clone git@github.com:GrinlexGH/itmo-sdt-lab-5.git
cd itmo-sdt-lab-5
python -c "from geometry import Circle, Rectangle; print(Rectangle.area(3, 4)); print(Circle.area(5))"

# Run tests
python -m unittest -v test_geometry.py
```

### Example usage

```python
from geometry import Circle, Rectangle, Square, Triangle

print("Circle area:", Circle.area(5))
print("Rectangle perimeter:", Rectangle.perimeter(3, 4))
print("Square area:", Square.area(4))
print("Triangle perimeter:", Triangle.perimeter(3, 4, 5))
```

## CI/CD

Workflow configuration: [.github/workflows/main.yml](.github/workflows/main.yml).

On every `push`, GitHub Actions runs `test_geometry.py` on both `ubuntu-latest` and `windows-latest` runners.

## Documentation

Full class and method reference: [docs/index.md](docs/index.md).

## Author

Temirbekov Maxim Kuanyshbekovich, group M3109
