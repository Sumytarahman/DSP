import numpy as np

x = np.array([1, 2, 3, 4])
y = np.array([2, 3, 4, 5])

corr = np.correlate(x, y, mode='full')

print("Signal x:", x)
print("Signal y:", y)
print("Correlation:", corr)
