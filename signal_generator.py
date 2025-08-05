import numpy as np


def generate_continous_signal(freqs, duration, sample_rate):
    t = np.linspace(-duration/2, duration/2, int(sample_rate * duration), endpoint=False)
    signal = sum(np.sin(2 * np.pi * f * t) for f in freqs)
    return t, signal