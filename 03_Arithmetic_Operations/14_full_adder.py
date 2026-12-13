a = int(input("Enter bit A (0 or 1): "))
b = int(input("Enter bit B (0 or 1): "))
cin = int(input("Enter Carry In (0 or 1): "))

sum_bit = a ^ b ^ cin
cout = (a & b) | (cin & (a ^ b))

print(f"Sum = {sum_bit}, Carry Out = {cout}")