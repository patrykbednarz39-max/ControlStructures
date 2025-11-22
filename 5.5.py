total_sum = 0
count = 0

while True:
    number = int(input("Wpisz liczbę (0 aby zakończyć): "))
    if number == 0:
        break
    total_sum += number
    count += 1

print(f"Suma wszystkich liczb to: {total_sum}")
if count > 0:
    mean = total_sum / count
    print(f"Średnia arytmetyczna to: {mean}")
else:
    print("Nie wpisano żadnych liczb (oprócz 0).")