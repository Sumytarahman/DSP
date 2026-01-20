import numpy as np
import matplotlib.pyplot as plt

# Signal
t = np.linspace(0, 1, 1000)
x = np.sin(2 * np.pi * 3 * t)

# Quantization
levels = 8
xq = np.round(x * levels) / levels

plt.plot(t, x, label="Original Signal")
plt.plot(t, xq, label="Quantized Signal", linestyle='--')
plt.legend()
plt.show()
