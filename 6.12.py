count = int(input("Number of products purchased: "))
price = float(input("Product price: "))

if count <= 2:
    total = count * price
else:
    total = 2 * price + (count - 2) * price * 0.75

print("Amount to pay:", f"{total:.2f}")
