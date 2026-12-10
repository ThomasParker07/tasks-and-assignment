import numpy as np
import sympy as sp

data = np.loadtxt("input.csv", delimiter=",")

a1 = data[0,0]
a2 = data[1,0]
a3 = data[2,0]
a4 = data[3,0]
a5 = data[4,0]

x = sp.symbols('x')

f = a1*sp.cos(a2*x + a3) + a4*sp.exp(-a5*x)

print("f(7) =", f.subs(x, 7))

second_derivative = sp.diff(f, x, 2)

print("Second derivative:", second_derivative)

integral = sp.integrate(f, (x, sp.pi, 2*sp.sqrt(10)))

print("Integral:", integral)

A = data[:, 1:6]

print("Matrix A:")
print(A)

print("A to the power of 4:")
print(np.linalg.matrix_power(A, 4))

print("Determinant: ", np.linalg.det(A))

print("Inverse:")
print(np.linalg.inv(A))

eigenvalues, eigenvectors = np.linalg.eig(A)

print("Eigenvalues:")
print(np.real_if_close(eigenvalues))

print("Eigenvectors:")
print(np.real_if_close(eigenvectors))
