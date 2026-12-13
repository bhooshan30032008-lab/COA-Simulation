a = input("Enter 4-bit Binary A (e.g. 1011): ").strip()
b = input("Enter 4-bit Binary B (e.g. 0110): ").strip()

# Pad to equal length
n = max(len(a), len(b))
a = a.zfill(n)
b = b.zfill(n)

carry = 0
result = ""

# Ripple carry from LSB (right) to MSB (left)
for i in range(n - 1, -1, -1):
    bit_a = int(a[i])
    bit_b = int(b[i])
    s = bit_a ^ bit_b ^ carry
    carry = (bit_a & bit_b) | (carry & (bit_a ^ bit_b))
    result = str(s) + result

print(f"Sum = {result}, Final Carry Out = {carry}")
print(f"Full Result = {carry}{result}")