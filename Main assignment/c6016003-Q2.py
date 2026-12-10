
import sympy as sp

x = sp.symbols('x')

f = sp.sin(x**2 + 3) - sp.exp(x) + 5*x**3 - 6*x**2 + 4

df = sp.diff(f, x)

xn = 1
n = 25

for i in range(0,n):
    xn1 = xn - float(f.subs(x,xn)) / float(df.subs(x,xn))

    if abs(xn1 - xn) < 0.000001:
        break

    xn = xn1

print(xn1)