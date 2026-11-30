def area(a, h):
    '''Принимает сторону a и высоту h, возвращает площадь треугольника'''
    return a * h / 2


def perimeter(a, b, c):
    '''Принимает стороны a, b и c, возвращает периметр треугольника'''
    if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
        raise ValueError("Triangle with these sides does not exist")
    return a + b + c
