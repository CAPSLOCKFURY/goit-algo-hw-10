import numpy as np
import scipy.integrate as spi

def f(x):
    return x ** 2

# Межі інтегрування
a = 0
b = 2

# Метод Монте-Карло

# Кількість випадкових точок
N = 10000

# Генеруємо N випадкових точок (x, y)
# x в діапазоні [a, b]
x_rand = np.random.uniform(a, b, N)

# Для y нам треба знати максимальне значення функції на цьому відрізку.
# Для x^2 на [0, 2] максимум це 2^2 = 4.
y_max = f(b)
y_rand = np.random.uniform(0, y_max, N)

# Перевіряємо, скільки точок потрапило під криву
# Умова: y_rand <= f(x_rand)
points_under_curve = y_rand <= f(x_rand)

# Кількість точок під кривою
count_under = np.sum(points_under_curve)

# Площа прямокутника, в якому ми "розкидали" точки (ширина * висота)
area_rectangle = (b - a) * y_max

# Обчислення інтеграла методом Монте-Карло
# Площа фігури = (К-сть точок під кривою / Загальна к-сть) * Площа прямокутника
monte_carlo_result = (count_under / N) * area_rectangle

# Перевірка SciPy quad
quad_result, error = spi.quad(f, a, b)

print(f"Інтеграл методом Монте-Карло (N={N}): {monte_carlo_result:.5f}")
print(f"Інтеграл функцією quad (SciPy):       {quad_result:.5f}")
print("-" * 40)
print(f"Абсолютна похибка (Монте-Карло vs quad): {abs(monte_carlo_result - quad_result):.5f}")