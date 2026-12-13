def to_bin(num, bits):
    return format(num & ((1 << bits) - 1), f'0{bits}b')

def from_bin(b_str):
    bits = len(b_str)
    val = int(b_str, 2)
    if b_str[0] == '1':
        val -= (1 << bits)
    return val

m = int(input("Enter Multiplicand (M): "))
q = int(input("Enter Multiplier (Q): "))
bits = 4  # 4-bit signed registers (-8 to +7)

A = 0
Q = q & ((1 << bits) - 1)
M = m & ((1 << bits) - 1)
Q_1 = 0
mask = (1 << bits) - 1

print(f"\nInit: A={to_bin(A, bits)} Q={to_bin(Q, bits)} Q-1={Q_1}")

for step in range(1, bits + 1):
    q0 = Q & 1
    if q0 == 1 and Q_1 == 0:
        A = (A - M) & mask
        op = "A = A - M"
    elif q0 == 0 and Q_1 == 1:
        A = (A + M) & mask
        op = "A = A + M"
    else:
        op = "No Op"

    # Arithmetic Right Shift (A, Q, Q-1)
    Q_1 = Q & 1
    Q = ((A & 1) << (bits - 1)) | (Q >> 1)
    sign_bit = A & (1 << (bits - 1))
    A = sign_bit | (A >> 1)

    print(f"Step {step} ({op:9s}): A={to_bin(A, bits)} Q={to_bin(Q, bits)} Q-1={Q_1}")

combined = to_bin(A, bits) + to_bin(Q, bits)
print(f"\nFinal Binary: {combined} -> Decimal Product: {from_bin(combined)}")