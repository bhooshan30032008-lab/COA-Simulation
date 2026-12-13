bin_str = input("Enter Binary Number: ").strip()

dec = 0
power = 0
for bit in reversed(bin_str):
    if bit == '1':
        dec += 2 ** power
    power += 1

print("Decimal Equivalent:", dec)