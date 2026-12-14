def rectangle(length: int, width: int) -> str:
    if not isinstance(length, int) or not isinstance(width, int):
        return "Enter valid values!"
    def area() -> int:
        return length * width
    def perimeter() -> int:
        return 2 * (length + width)
    return f"Rectangle area: {area()}\nRectangle perimeter: {perimeter()}"

print(rectangle(2, 10))

print(rectangle('2', 10))