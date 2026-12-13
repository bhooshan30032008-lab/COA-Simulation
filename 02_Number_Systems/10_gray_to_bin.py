gray_str = input("Enter Gray Code: ").strip()

# MSB remains the same
bin_str = gray_str[0]

# XOR previous binary bit with current gray bit
for i in range(1, len(gray_str)):
    bin_str += '0' if bin_str[i - 1] == gray_str[i] else '1'

print("Binary Equivalent:", bin_str)