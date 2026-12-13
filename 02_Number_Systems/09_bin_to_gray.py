bin_str = input("Enter Binary Number: ").strip()

# MSB remains the same
gray = bin_str[0]

# XOR adjacent binary bits
for i in range(1, len(bin_str)):
    gray += '0' if bin_str[i - 1] == bin_str[i] else '1'

print("Gray Code:", gray)