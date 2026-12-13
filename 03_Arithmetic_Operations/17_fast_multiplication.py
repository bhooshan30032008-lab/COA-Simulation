m = int(input("Enter Multiplicand (M): "))
q = int(input("Enter Multiplier (Q): "))
bits = 4

# Extend Q with trailing 0 for bit-pair recoding
q_bits = [int(b) for b in format(q & ((1 << bits) - 1), f'0{bits}b')] + [0]

# Recode pairs from right to left: (q_{i+1}, q_i, q_{i-1})
recoded = []
for i in range(bits - 1, -1, -2):
    triple = (q_bits[i - 1], q_bits[i], q_bits[i + 1])
    table = {
        (0, 0, 0): 0,  (0, 0, 1): +1,
        (0, 1, 0): +1, (0, 1, 1): +2,
        (1, 0, 0): -2, (1, 0, 1): -1,
        (1, 1, 0): -1, (1, 1, 1): 0
    }
    recoded.append(table[triple])

print("Bit-Pair Recoded Multipliers (LSB to MSB):", recoded)

product = 0
for idx, factor in enumerate(recoded):
    partial = (factor * m) << (2 * idx)
    print(f"Pair {idx + 1} (factor {factor:+d}): shifted partial product = {partial}")
    product += partial

print("Final Product:", product)