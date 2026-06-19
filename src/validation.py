from src.constants import BOLTZMANN, PI, SPEED_OF_LIGHT
from numpy.typing import ArrayLike
import numpy as np

def rayleigh_jeans(
    omega: ArrayLike,
    temperature: float
) -> np.ndarray:
    """
    Ley de Rayleigh-Jeans.

    Parameters
    ----------
    omega : float or ndarray
        Frecuencia angular (rad/s)

    temperature : float
        Temperatura en kelvin

    Returns
    -------
    float or ndarray
        u_RJ(omega)
    """
    omega = np.asarray(omega)
    return (
        BOLTZMANN * temperature * omega**2
        / (PI**2 * SPEED_OF_LIGHT**3)
    )