import numpy as np
import matplotlib.pyplot as plt

fs = 10          # low sampling frequency
f = 8            # signal frequency (greater than fs/2)
t = np.linspace(0, 1, 1000)
ts = np.arange(0, 1, 1/fs)

x = np.sin(2 * np.pi * f * t)
xs = np.sin(2 * np.pi * f * ts)

plt.plot(t, x, label="Original Signal")
plt.stem(ts, xs, linefmt='r-', markerfmt='ro', basefmt='k-', label="Aliased Signal")
plt.legend()
plt.show()
