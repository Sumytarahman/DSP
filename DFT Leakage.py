import numpy as np
import matplotlib.pyplot as plt

N = 64
n = np.arange(N)

# Non-integer frequency
x = np.sin(2 * np.pi * 5.5 * n / N)

X = np.fft.fft(x)

plt.stem(np.abs(X))
plt.title("DFT Leakage")
plt.xlabel("k")
plt.ylabel("|X[k]|")
plt.show()
