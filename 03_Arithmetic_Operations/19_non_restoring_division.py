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

    # If A >= 0 subtract M, else add M
    if A >= 0:
        A = A - M
        op = "A>=0: A = A - M"
    else:
        A = A + M
        op = "A<0 : A = A + M"

    # Set Q0 based on new sign of A
    if A >= 0:
        Q = Q | 1
    else:
        Q = Q & ~1

    print(f"Step {step} ({op:15s}): A={format(A & 0b11111, f'0{bits+1}b')} Q={format(Q, f'0{bits}b')}")

# Final restoration if A is negative
if A < 0:
    A = A + M
    print(f"Final Restore (A<0): A = A + M -> A={A}")

print(f"\nQuotient (Q) = {Q}, Remainder (A) = {A}")