a = int(input("Enter bit A (0 or 1): "))
b = int(input("Enter bit B (0 or 1): "))

sum_bit = a ^ b       # XOR gate for Sum
carry_bit = a & b     # AND gate for Carry

print(f"Sum = {sum_bit}, Carry = {carry_bit}")