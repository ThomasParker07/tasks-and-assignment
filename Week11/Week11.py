import matplotlib.pyplot as plt
import math

def f(xn,yn):
    return 2*xn**2*yn

def y(x):
    return math.exp((2*x**3)/3)

x0 = 0
y0 = 1
xn = x0
yn = y0

h = 0.05
n = 20

x_values = [x0]
y_values = [y0]

for i in range(0,n):
    xn1 = round(xn + h, 2)
    yn1 = yn + h * f(xn,yn)

    x_values.append(xn1)
    y_values.append(yn1)

    xn = xn1
    yn = yn1

exact_values = []

for x in x_values:
    exact_values.append(y(x))

plt.plot(x_values, y_values, label="Euler Approximation")
plt.plot(x_values, exact_values, label="Exact Solution")

plt.legend()
plt.show()

y_estimate = y_values[-1]
y_true = exact_values[-1]

percentage_error = abs((y_estimate - y_true) / y_true) * 100

print("Numerical estimate:", y_estimate)
print("Analytical solution:", y_true)
print("Percentage error:", percentage_error, "%")