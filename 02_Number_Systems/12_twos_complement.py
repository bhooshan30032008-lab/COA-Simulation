bin_str = input("Enter Binary Number: ").strip()

# Step 1: Find 1's complement
ones = ['1' if bit == '0' else '0' for bit in bin_str]

# Step 2: Add 1 from right to left
carry = 1
for i in range(len(ones) - 1, -1, -1):
    if ones[i] == '1' and carry == 1:
        ones[i] = '0'
    elif ones[i] == '0' and carry == 1:
        ones[i] = '1'
        carry = 0

print("2's Complement:", "".join(ones))