hours = int(input("Enter parking hours: "))

if 1 <= hours <= 2:
    fee = 5
elif 3 <= hours <= 6:
    fee = 15
else:
    fee = 20

print("Parking fee:", fee, "PLN")
