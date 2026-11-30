def area(a):
    '''Принимает число a, возвращает площадь квадрата со стороной a'''
    return a * a


def perimeter(a):
    '''Принимает число a, возвращает периметр квадрата со стороной a'''
    if not isinstance(a, (int, float)) or isinstance(a, bool):
        raise TypeError("Side must be a number")
    return 4 * a
