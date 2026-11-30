import math

def area(r):
    '''
    Функция принимает радиус круга r, а возвращает площадь круга
    '''
    if r < 0:
        raise ValueError("Radius cannot be negative")
    return math.pi * r * r

def perimeter(r):
    '''
    Функция принимает радиус круга r, а возвращает длину окружности.
    '''
    return 2 * math.pi * r
