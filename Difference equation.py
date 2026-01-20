import numpy as np
import matplotlib.pyplot as plt

x = np.ones(20)      # input signal
y = np.zeros(len(x)) # output signal

for n in range(1, len(x)):
    y[n] = x[n] + 0.5 * y[n-1]

plt.stem(y)
plt.title("Difference Equation Filtering")
plt.xlabel("n")
plt.ylabel("y[n]")
plt.show()
