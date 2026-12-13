Q = int(input("Enter Positive Dividend (Q): "))
M = int(input("Enter Positive Divisor (M): "))
bits = 4

A = 0
mask = (1 << bits) - 1

print(f"\nInit: A={format(A, f'0{bits+1}b')} Q={format(Q, f'0{bits}b')}")

for step in range(1, bits + 1):
    # Left shift (A, Q)
    msb_q = (Q >> (bits - 1)) & 1
    A = (A << 1) | msb_q
    Q = (Q << 1) & mask

    # Subtract M from A
    A = A - M
    if A < 0:
        Q = Q & ~1      # Set Q0 = 0
        A = A + M       # Restore A
        action = "A<0: Q0=0 & Restore A"
    else:
        Q = Q | 1       # Set Q0 = 1
        action = "A>=0: Q0=1"

    print(f"Step {step} ({action:21s}): A={format(A, f'0{bits+1}b')} Q={format(Q, f'0{bits}b')}")

print(f"\nQuotient (Q) = {Q}, Remainder (A) = {A}")