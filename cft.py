import numpy as np

def continuous_fourier_transform(signal, t, omega_values):
    dt = t[1] - t[0] #time step
    F = []
    for omega in omega_values:
        integrand = signal * np.exp(-1j * omega * t)
        F.append(np.sum(integrand) * dt)
    return np.array(F)