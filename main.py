import numpy as np
import matplotlib.pyplot as plt
from signal_generator import generate_continous_signal
from cft import continuous_fourier_transform

# Parameters
freqs = [5, 10, 20]  # Frequencies to include in signal
duration = 5         # Duration of signal (seconds)
sample_rate = 1000   # Sampling density (the finer, the more "continuous")

# Generate Signal
t, signal = generate_continous_signal(freqs, duration, sample_rate)

# Frequency range for analysis
omega = np.linspace(-100, 100, 2000)  # Angular frequencies

# Perform Continuous Fourier Transform
F = continuous_fourier_transform(signal, t, omega)

# Plot Time Domain Signal
plt.figure()
plt.plot(t, signal)
plt.title('Time Domain Signal')
plt.xlabel('Time (s)')
plt.ylabel('Amplitude')

# Plot Frequency Domain Magnitude Spectrum
plt.figure()
plt.plot(omega/(2*np.pi), np.abs(F))  # Convert omega to Hz for x-axis
plt.title('Frequency Domain (Magnitude Spectrum)')
plt.xlabel('Frequency (Hz)')
plt.ylabel('Magnitude')

plt.show()
