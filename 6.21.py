amount = int(input("Enter the amount in PLN: "))

c5 = amount // 5
amount %= 5

c2 = amount // 2
amount %= 2

c1 = amount

print("5 PLN coins:", c5)
print("2 PLN coins:", c2)
print("1 PLN coins:", c1)
