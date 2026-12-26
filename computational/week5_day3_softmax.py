"""Week 5 milestone: softmax and temperature, plus precision and recall.

Example numbers only. Educational, not investment advice.
"""
import numpy as np


def softmax(scores, temperature):
    scaled = np.array(scores) / temperature  # high temperature shrinks the gaps
    powers = np.exp(scaled)                  # makes every score positive
    return powers / powers.sum()             # shares that add up to 1


for t in [0.5, 1, 2, 100]:
    print(t, softmax([3, 2, 1], t).round(2))

# 10 drugs really work, 26 looked good, 8 of those 26 really work
really_work, looked_good, both = 10, 26, 8
print(f"precision {both / looked_good:.0%}")  # divide by what you picked
print(f"recall {both / really_work:.0%}")     # divide by what is really there
