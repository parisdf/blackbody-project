import numpy as np


from src.integrals import (
    energy_density,
    photon_density
 )

def test_energy_density_scaling():
    """
    Verifica que la energía por unidad de volumen escala como T^4.
    """
    T1 = 1000
    T2 = 2000
    
    ratio = energy_density(T2) / energy_density(T1)
    
    expected = (T2 / T1)**4
    
    assert np.isclose(ratio, expected, rtol=1e-3)
    
def test_photon_density_scaling():
    """
    Verifica que el número de fotones por unidad de volumen escala como T^3.
    """
    T1 = 1000
    T2 = 2000
    
    ratio = photon_density(T2) / photon_density(T1)
    
    expected = (T2 / T1)**3
    
    assert np.isclose(ratio, expected, rtol=1e-3)
