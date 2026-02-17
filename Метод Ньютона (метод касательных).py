import math


def f(x):
    # Первая функция: x^3 + 2x^2 - 5x - 6
    return x ** 3 + 2 * x ** 2 - 5 * x - 6


def f_derivative(x):
    # Её производная: 3x^2 + 4x - 5
    return 3 * x ** 2 + 4 * x - 5


def g(x):
    # Вторая функция: e^x - 2x - 1
    return math.exp(x) - 2 * x - 1


def g_derivative(x):
    # Её производная: e^x - 2
    return math.exp(x) - 2


def newton_method(func, deriv, x0, eps, max_iter=100):
    x = x0

    for i in range(max_iter):
        x_next = x - func(x) / deriv(x)

        if abs(x_next - x) < eps:
            return x_next, i + 1

        x = x_next

    return x, max_iter


# Решение первого уравнения
print("Метод Ньютона:")
root, iter_count = newton_method(f, f_derivative, 1.5, 1e-6)
print(f"Корень уравнения: {root}")
print(f"Кол-во итераций: {iter_count}")
print()

# Решение второго уравнения
print("Метод Ньютона:")
root, iter_count = newton_method(g, g_derivative, 1.5, 1e-6)
print(f"Корень уравнения: {root}")
print(f"Кол-во итераций: {iter_count}")