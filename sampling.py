import numpy as np
import matplotlib.pyplot as plt

# Continuous signal
t = np.linspace(0, 1, 1000)
x = np.sin(2 * np.pi * 5 * t)

# Sampling
fs = 20  # sampling frequency
ts = np.arange(0, 1, 1/fs)
xs = np.sin(2 * np.pi * 5 * ts)

plt.plot(t, x, label="Continuous Signal")
plt.stem(ts, xs, linefmt='r-', markerfmt='ro', basefmt='k-', label="Sampled Signal")
plt.legend()
plt.show()
