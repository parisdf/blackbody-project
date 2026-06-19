import numpy as np

from scipy.integrate import quad

from src.constants import SPEED_OF_LIGHT, HBAR, BOLTZMANN, PI


def dimensionless_integrand(x: float) -> float:
    """
    Integrando adimensional para la energía total por unidad de volumen.

    Parameters
    ----------
    x : float
        Variable adimensional (ħω / kT)

    Returns
    -------
    float
        Valor del integrando adimensional.
    """
    return x**3 / np.expm1(x)  # expm1(x) = exp(x) - 1, para evitar problemas numéricos cuando x es pequeño


def energy_density( temperature: float) -> float:
    """
    Calcula la energía total por unidad de volumen para un gas de fotones a una temperatura dada.
    """
    integral, error = quad(dimensionless_integrand, 0, 50)
    
    prefactor = (BOLTZMANN * temperature)**4 / (PI**2 * SPEED_OF_LIGHT**3 * HBAR**3)
    return prefactor * integral

def total_energy(
    volume: float,
    temperature: float
) -> float:
    """
    Calcula la energía total en un volumen dado a una temperatura dada.
    """
    return energy_density(temperature) * volume



def photon_integrand(x: float) -> float:
    """
    Integrando adimensional para el número total de fotones por unidad de volumen.

    Parameters
    ----------
    x : float
        Variable adimensional (ħω / kT)

    Returns
    -------
    float
        Valor del integrando adimensional.
    """
    return x**2 / np.expm1(x)  # expm1(x) = exp(x) - 1, para evitar problemas numéricos cuando x es pequeño

def photon_density(temperature: float) -> float:
    """
    Calcula el número total de fotones por unidad de volumen para un gas de fotones a una temperatura dada.
    """
    integral, _ = quad(photon_integrand, 0, 50)
    
    prefactor = (BOLTZMANN * temperature)**3 / (PI**2 * SPEED_OF_LIGHT**3 * HBAR**3)
    return prefactor * integral

def total_photons(
    volume: float,
    temperature: float
) -> float:
    """
    Calcula el número total de fotones en un volumen dado a una temperatura dada.
    """
    return photon_density(temperature) * volume