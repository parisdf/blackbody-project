"""
Densidad de estados para un gas de fotones.
"""

import numpy as np
from numpy.typing import ArrayLike

from src.constants import SPEED_OF_LIGHT, PI


def density_of_states(
    omega: ArrayLike,
    volume: float
    ) -> np.ndarray:
    """
    Calcula la densidad de estados para un gas de fotones.

    Parameters
    ----------
    omega : np.ndarray
        Frecuencia angular (rad/s).
    volume : float
        Volumen del sistema (m^3).

    Returns
    -------
    np.ndarray
        Densidad de estados por unidad de volumen (1/(m^3 * rad/s)).
    """
    omega = np.asarray(omega)
    
    
    return volume * omega**2 / (PI**2 * SPEED_OF_LIGHT**3)