# Computational track, week 1: how computers work

Drills from week 1, with my answers and the corrections. Keeping the mistakes in on purpose: they show what I fixed.

## Binary

Place values for 8 bits: 128, 64, 32, 16, 8, 4, 2, 1. Start at the biggest and ask "does it fit in what is left?"

| Decimal | 8 bit binary | Note |
|---|---|---|
| 42 | 00101010 | First wrote 101010: right value, but not padded to 8 bits |
| 200 | 11001000 | |
| 01011011 | 91 | 64 + 16 + 8 + 2 + 1 |
| 65 (`A`) | 01000001 | First wrote 00010001, which is 17. Fixed with the table method |
| 70 (`F`) | 01000110 | 64 + 4 + 2 |
| 67 (`C`) | 01000011 | |

**Values = 2 to the power of bits.** 4 bits = 16 values, 6 bits = 64, 8 bits (1 byte) = 256, 16 bits = 65,536. (I first said a byte holds 8 values and 4 bits hold 8: I was counting switches, not patterns.)

## Text as bytes

ASCII gives each English character one byte (`A` = 65). One byte can only hold 256 values, so Unicode numbers every character in the world and UTF-8 stores them in 1 to 4 bytes. That is why Chinese text and emoji cost more tokens.

## CPU vs GPU vs memory

- **CPU:** a few powerful cores (professors). Good at complex, step by step logic.
- **GPU:** thousands of simple cores working in groups on the same instruction (a stadium). Good at many independent sums at once.
- **RAM:** the desk. Fast, limited, wiped when power goes (why unsaved work is lost).
- **SSD:** the filing cabinet. Big, permanent, slow.

**Worked example:** 1 million independent multiplications.
- CPU, 16 cores: 1,000,000 / 16 = 62,500 steps
- GPU, about 17,000 cores: 1,000,000 / 17,000 = about 59 steps

A GPU does not help when each step depends on the one before (for example compound interest year by year). An LLM is both: sequential across tokens, parallel inside each token.

**Matrix multiplication** is many weighted sums at once. Example: 2 patients x 3 inputs times 3 inputs x 2 scores gives 4 scores from 12 independent multiplications.

## Model memory

- 70B weights at 16 bit = 70 billion x 2 bytes = 140 GB, so 2 NVIDIA H100s (80 GB each) just to hold it. (I first wrote 1.12 TB: I multiplied by 16 bits instead of 2 bytes.)
- At 4 bit: 70 billion x 0.5 bytes = 35 GB, so 1 H100.
- 13B at 16 bit = 26 GB; at 4 bit = 6.5 GB. 30B at 8 bit = 30 GB.

## Floating point

- Scientific notation: 4,500 = 4.5 x 10^3, 0.00032 = 3.2 x 10^-4.
- `0.1 + 0.2` gives `0.30000000000000004` because 0.1 cannot be stored exactly in binary (like 1/3 in decimal). Halves of halves (0.5, 0.25) are exact.
- Training uses BF16, which keeps range and gives up precision: a slightly blurred number is fine, a tiny update rounded to zero is lost.

## Milestone: why AI needs GPUs (5 sentences)

(final version due Sunday)
