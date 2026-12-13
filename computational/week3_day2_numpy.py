# Week 3 Day 2: first steps in NumPy
import numpy as np

caps_list = [0.74, 1.5, 0.90]
print(caps_list * 2)            # a list REPEATS: [0.74, 1.5, 0.9, 0.74, 1.5, 0.9]
print(np.array(caps_list) * 2)  # an array MULTIPLIES: [1.48 3.   1.8 ]

# Made up prices and shares outstanding (billions)
prices = np.array([10.0, 30.0, 12.0])
shares = np.array([0.074, 0.05, 0.075])
caps = prices * shares          # one line, no loop
print(caps, caps.sum())         # [0.74 1.5  0.9 ] 3.14
# Note: price + shares would compute, but the number means nothing. Check units.


def average_cap(caps_array):
    return np.mean(caps_array)


result = average_cap(caps)      # variable names must match when printing
print(result)                   # 1.0466...


def total_cap(caps_array):
    return np.sum(caps_array)


print(total_cap(np.array([0.74, 1.5, 0.9])))  # 3.14


def avg(a):
    return np.mean(a)           # without return, x would be None


x = avg(np.array([1, 2, 3]))
print(x)                        # 2.0
