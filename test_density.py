import numpy as np
from src.density_of_states import density_of_states

V = 1.0

omega = 1e10

g1 = density_of_states(omega, V)
g2 = density_of_states(2 * omega, V)

print("g(w) =", g1)
print("g(2w) =", g2)
print("cociente =", g2 / g1)