number = int(input("Enter decimal number: "))
n = number
binary = ""

while n > 0:
    binary = str(n % 2) + binary
    n //= 2

print(f"{number}(10) = {binary}(2)")
