# Week 3 Day 3: vectors and the dot product
# A dot product is a shopping receipt: multiply each line, then total the bill.
# Adding vectors gives a vector. A dot product gives ONE number.
import numpy as np


def dot(a, b):
    total = 0
    for i in range(len(a)):
        total = total + a[i] * b[i]
    return total


print(dot([2, 0, 1], [3, 4, 5]))                          # 11
print(np.dot(np.array([2, 0, 1]), np.array([3, 4, 5])))   # 11

# Made up companies scored on [oncology, rare disease, cell therapy]
x = np.array([1, 1, 0])
y = np.array([1, 0, 0])
z = np.array([0, 0, 1])
print(np.dot(x, y), np.dot(x, z), np.dot(y, z))  # 1 0 0
# x and y overlap on oncology. z is pure cell therapy and overlaps with neither.

# The generalist problem: more 1s means a bigger score with everyone.
w = np.array([1, 1, 1])
print(np.dot(w, x), np.dot(w, y), np.dot(w, z))  # 2 1 1
# Fix (Week 4): cosine similarity divides out vector size and compares direction only.
