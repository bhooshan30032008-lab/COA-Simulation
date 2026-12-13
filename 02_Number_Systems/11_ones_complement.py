bin_str = input("Enter Binary Number: ").strip()

ones = ""
for bit in bin_str:
    ones += '1' if bit == '0' else '0'

print("1's Complement:", ones)