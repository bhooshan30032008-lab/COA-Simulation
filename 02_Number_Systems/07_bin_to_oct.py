bin_str = input("Enter Binary Number: ").strip()

# Pad left with zeros so length is a multiple of 3
while len(bin_str) % 3 != 0:
    bin_str = '0' + bin_str

oct_str = ""
for i in range(0, len(bin_str), 3):
    group = bin_str[i:i+3]
    val = int(group[0]) * 4 + int(group[1]) * 2 + int(group[2]) * 1
    oct_str += str(val)

print("Octal Equivalent:", oct_str)