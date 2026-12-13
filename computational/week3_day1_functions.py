# Week 3 Day 1: functions
# Educational drills. Market caps are approximate (Nov 2026), from my coverage shortlist.

mcaps = {"OLMA": 0.74, "IMCR": 1.5, "SNDX": 0.90}


def size_label(mcap_bn):
    # elif only runs if the first test failed, so it already knows mcap_bn >= 1.
    # My first version added "and mcap_bn > 1", which left a gap:
    # size_label(1) fell through to "large".
    if mcap_bn < 1:
        return "small"
    elif mcap_bn < 5:
        return "mid"
    else:
        return "large"


print(size_label(0.74), size_label(1), size_label(1.5), size_label(5))  # small mid mid large


# print shows, return hands back.
# Without return, a function hands back None.
def double(x):
    return x * 2


result = double(4)
print(result)  # 8


def above(caps, threshold):
    result = []                       # [] is a list, {} is a dictionary
    for ticker in caps:               # looping a dictionary gives the keys
        if caps[ticker] > threshold:  # look up the value for this key
            result.append(ticker)     # .append is a list method
    return result


print(above(mcaps, 0.8))  # ['IMCR', 'SNDX']

# Tickers ordered by value, largest first (sorted alone sorts keys A to Z)
print(sorted(mcaps, key=mcaps.get, reverse=True))  # ['IMCR', 'SNDX', 'OLMA']
