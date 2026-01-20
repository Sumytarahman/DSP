import numpy as np

N = 32
x = np.random.rand(N)

X = np.fft.fft(x)
x_recovered = np.fft.ifft(X)

print("Original Signal:\n", x)
print("Recovered Signal:\n", np.real(x_recovered))
