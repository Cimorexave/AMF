import sympy as sp
import numpy as np
import matplotlib.pyplot as plt

x = sp.Symbol('x')

f_expr = x ** sp.Rational(1, 4)
g_expr = x ** sp.Rational(1, 3)

def taylor_approximation(f_expr, var, a, n):
    taylor_poly = 0
    
    for k in range(n + 1):
        f_prime = sp.diff(f_expr, var, k)
        f_at_a = f_prime.subs(var, a)
        term = (f_at_a / sp.factorial(k)) * (var - a)**k
        taylor_poly += term

    taylor_poly = sp.simplify(taylor_poly)
    taylor_numerical = sp.lambdify(var, taylor_poly, 'numpy')
    return taylor_numerical

T_f_numerical = taylor_approximation(f_expr, x, 17, 3)
T_g_numerical = taylor_approximation(g_expr, x, 26, 3)

print(f"Real f(17): {f_expr.subs(x, 17):.6f}")
print(f"Taylor f approx at 17: {T_f_numerical(17):.6f}")
for i in range(7, 28):
    print(f"Taylor f approx at {i}: {T_f_numerical(i):.6f}")
print(f"Real g(26): {g_expr.subs(x, 26):.6f}")
print(f"Taylor g approx at 26: {T_g_numerical(26):.6f}")
for i in range(16, 37):
    print(f"Taylor g approx at {i}: {T_g_numerical(i):.6f}")
