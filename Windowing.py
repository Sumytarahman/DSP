import numpy as np
import matplotlib.pyplot as plt

N = 64
n = np.arange(N)

x = np.sin(2 * np.pi * 5.5 * n / N)
window = np.hamming(N)

xw = x * window
Xw = np.fft.fft(xw)

plt.stem(np.abs(Xw))
plt.title("Windowing Effect (Hamming)")
plt.xlabel("k")
plt.ylabel("|X[k]|")
plt.show()
