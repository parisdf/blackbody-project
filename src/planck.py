import numpy as np
from numpy.typing import ArrayLike
from src.constants import HBAR
from src.density_of_states import density_of_states
from src.distributions import bose_einstein_photons


def planck_spectrum(
    omega: ArrayLike,
    temperature: float,
    volume: float = 1.0
) -> np.ndarray:
    """
    Calcula el espectro de Planck para un gas de fotones.

    Parameters
    ----------
    omega : np.ndarray
        Frecuencia angular (rad/s).
    temperature : float
        Temperatura del sistema (K).
    volume : float, optional
        Volumen del sistema (m^3), por defecto 1.0.

    Returns
    -------
    np.ndarray
        Espectro de Planck (energía por unidad de volumen por unidad de frecuencia angular).
    """
    g = density_of_states(omega, volume)
    n = bose_einstein_photons(omega, temperature)
    
    return HBAR * omega * g * n / volume