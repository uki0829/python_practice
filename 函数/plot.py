import sympy as sy
import matplotlib.pyplot as plt

p = sy.symbols("p")


def d(p):
    return 6 - p**2


print(sy.diff(d(p), p))

sy.plot(d(p), (p, 0, 10))
