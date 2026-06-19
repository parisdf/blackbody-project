import numpy as np

from src.distributions import bose_einstein_photons

T = 300.0

omega = np.array([
    1e10,
    1e12,
    1e14
])

n = bose_einstein_photons(omega, T)


print (n)