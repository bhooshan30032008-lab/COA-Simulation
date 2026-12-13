bin_str = input("Enter Binary Number: ").strip()

# Pad left with zeros so length is a multiple of 4
while len(bin_str) % 4 != 0:
    bin_str = '0' + bin_str

hex_chars = "0123456789ABCDEF"
hex_str = ""
for i in range(0, len(bin_str), 4):
    group = bin_str[i:i+4]
    val = int(group[0]) * 8 + int(group[1]) * 4 + int(group[2]) * 2 + int(group[3]) * 1
    hex_str += hex_chars[val]

print("Hexadecimal Equivalent:", hex_str)