total = 0
program = input("Select washing program: (j)acket, (u)nderwear, (s)hoes: ")

if program == "j":
    total = 40
elif program == "u":
    total = 70
elif program == "s":
    total = 20

if input("Extra rinse? (y/n): ") == "y":
    total += 15
if input("Extra spin? (y/n): ") == "y":
    total += 9

print("Total washing time:", total, "minutes")
