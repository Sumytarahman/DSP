import numpy as np
import matplotlib.pyplot as plt

n = np.arange(-10, 11)
x = np.sin(0.3 * np.pi * n)

# Time shifting
x_shift = np.sin(0.3 * np.pi * (n - 3))

# Time scaling
x_scale = np.sin(0.3 * np.pi * (2 * n))

# Time reversal
x_reverse = np.sin(0.3 * np.pi * (-n))

plt.subplot(4,1,1)
plt.stem(n, x)
plt.title("Original Signal")

plt.subplot(4,1,2)
plt.stem(n, x_shift)
plt.title("Time Shifted")

plt.subplot(4,1,3)
plt.stem(n, x_scale)
plt.title("Time Scaled")

plt.subplot(4,1,4)
plt.stem(n, x_reverse)
plt.title("Time Reversed")

plt.tight_layout()
plt.show()
