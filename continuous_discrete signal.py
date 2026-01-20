import numpy as np
import matplotlib.pyplot as plt

# Continuous signal
t = np.linspace(0, 1, 1000)
xc = np.sin(2 * np.pi * 5 * t)

# Discrete signal
n = np.arange(0, 20)
xd = np.sin(2 * np.pi * 0.2 * n)

plt.subplot(2,1,1)
plt.plot(t, xc)
plt.title("Continuous Signal")

plt.subplot(2,1,2)
plt.stem(n, xd)
plt.title("Discrete Signal")

plt.tight_layout()
plt.show()
