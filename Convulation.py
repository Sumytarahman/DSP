import numpy as np

x = np.array([1, 2, 3])
h = np.array([1, 1, 1])

y = np.convolve(x, h)

print("Signal x:", x)
print("Impulse response h:", h)
print("Convolution y:", y)
