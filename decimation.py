import numpy as np
import matplotlib.pyplot as plt

n = np.arange(0, 40)
x = np.sin(2 * np.pi * 0.1 * n)

M = 2   # decimation factor
x_dec = x[::M]

plt.subplot(2,1,1)
plt.stem(n, x)
plt.title("Original Signal")

plt.subplot(2,1,2)
plt.stem(np.arange(0, len(x_dec)), x_dec)
plt.title("Decimated Signal (M=2)")

plt.tight_layout()
plt.show()
