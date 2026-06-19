import numpy as np
from numpy.typing import ArrayLike
from src.constants import HBAR, BOLTZMANN


def bose_einstein_photons(
    omega: ArrayLike,
    temperature: float
    ) -> np.ndarray:
    """
    Calcula la distribución de Bose-Einstein para fotones.

    Parameters
    ----------
    omega : np.ndarray
        Frecuencia angular (rad/s).
    temperature : float
        Temperatura del sistema (K).

    Returns
    -------
    np.ndarray
        Distribución de Bose-Einstein para fotones.
    """
    omega = np.asarray(omega)
    
    x = HBAR * omega / (BOLTZMANN * temperature)
    return 1.0 / np.expm1(x)  # expm1(x) = exp(x) - 1, para evitar problemas numéricos cuando x es pequeño