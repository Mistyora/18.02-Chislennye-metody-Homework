import math


def f(x):
    # Первая функция: x^3 + 2x^2 - 5x - 6
    return x ** 3 + 2 * x ** 2 - 5 * x - 6


def g(x):
    # Вторая функция: e^x - 2x - 1
    return math.exp(x) - 2 * x - 1


def bisection_method(func, a, b, eps):
    if func(a) * func(b) > 0:
        return None, 0

    iterations = 0

    while (b - a) > eps:
        x = (a + b) / 2
        iterations += 1

        if func(a) * func(x) <= 0:
            b = x
        else:
            a = x

    x = (a + b) / 2
    return x, iterations


# Решение первого уравнения
print("Метод половинного деления:")
root, iter_count = bisection_method(f, 1, 2, 1e-6)
print(f"Корень уравнения: {root}")
print(f"Кол-во итераций: {iter_count}")
print()

# Решение второго уравнения
print("Метод половинного деления:")
root, iter_count = bisection_method(g, 1, 2, 1e-6)
print(f"Корень уравнения: {root}")
print(f"Кол-во итераций: {iter_count}")