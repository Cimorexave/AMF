import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from sympy import Symbol, integrate, sin, sqrt, lambdify, simplify, pi as spi

x = Symbol('x')

def u3(x):
    return x**2 - x + sp.Rational(1, 6)

def e3(x):
    return sp.sqrt(180) * u3(x)

def f(x):
    return sp.sin(spi * x)

def T(x):
    return spi + (spi**3 / sp.Rational(2)) * x**2

def inner_product_L2(f_expr, g_expr, var, a=0, b=1):
    integrand = f_expr * g_expr
    return integrate(integrand, (var, a, b))

f_e3_const = inner_product_L2(f(x), e3(x), x)


def fhat(x):
    return (2 / spi) + f_e3_const * e3(x)

fhat_expr = simplify(fhat(x))
T_expr = T(x)

fhat_numerical = lambdify(x, fhat_expr, 'numpy')
T_numerical = lambdify(x, T_expr, 'numpy')
f_numerical =lambdify(x, f(x),'numpy')

x_vals = np.linspace(0, 1, 400)

y_fhat = fhat_numerical(x_vals)
y_T = T_numerical(x_vals)
y_f = f_numerical(x_vals)

plt.figure(figsize=(10, 6))

plt.plot(x_vals, y_fhat, label='$\\hat{f}(x)$', 
         color='blue')

plt.plot(x_vals, y_T, label='$T(x)$', 
color='red')

plt.plot(x_vals, y_f, label='$f(x)$', 
         color='green', linestyle='--')

plt.title('$\\hat{f}(x)$ and $T(x)$ on $[0, 1]$')
plt.xlabel('$x$')
plt.ylabel('$f$')
plt.grid(True, linestyle=':', alpha=0.6)
plt.legend()
plt.show()