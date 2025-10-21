from sympy import Symbol, integrate, Rational, sin, pi as spi, sqrt, simplify  
x = Symbol('x')

def inner_product_L2(f_expr, g_expr, var, a=0, b=1):
    integrand = f_expr * g_expr
    return integrate(integrand, (var, a, b))

def u2(x):
    return (x - Rational(1,2))
def u3(x):
    return (x**2 - x + Rational(1,6))
def u4(x):
    return ((x**3) - (Rational(3,2)*(x**2)) + (Rational(3,5)*x) - Rational(1,20))

u2_u2 = inner_product_L2(u2(x), u2(x), x)
print(f'inner prod u2,u2 = {u2_u2}')
u3_u3 = inner_product_L2(u3(x), u3(x), x)
print(f'inner prod u3,u3 = {u3_u3}')
u4_u4 = inner_product_L2(u4(x), u4(x), x)
print(f'inner prod u4,u4 = {u4_u4}')

def e1(x):
    return 1
def e2(x):
    return (sqrt(12))*u2(x)
def e3(x):
    return (sqrt(180))*u3(x)
def e4(x):
    return (sqrt(2800))*u4(x)

def f(x):
    return sin(spi * x)

f_e1 = inner_product_L2(f(x), e1(x), x)
print(f'f_e1 = {f_e1}')
f_e2 = inner_product_L2(f(x), e2(x), x)
print(f'f_e2 = {f_e2}')
f_e3 = inner_product_L2(f(x), e3(x), x)
print(f'f_e3 = {f_e3}')
f_e4 = inner_product_L2(f(x), e4(x), x)
print(f'f_e4 = {f_e4}')

# c3_e3 = (-6*sqrt(5)*(Rational(-1,(6*pi)) + Rational(2,pi**3)) + 6*sqrt(5)*(Rational(-2/pi**3) + Rational(1,(6*pi)))) # *sqrt(180)*(x**2- x +Rational(1,6))
# print(f'c3_e3 =  {c3_e3}')
def fhat(x):
    return (2/ spi) + f_e3 * e3(x)
print(f'fhat = {simplify(fhat(x))}') 

