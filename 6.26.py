correct_pin = "0805"

for _ in range(3):
    pin = input("Enter the PIN code: ")
    if pin == correct_pin:
        print("PIN correct")
        break
    else:
        print("Incorrect...")

else:
    print("Sorry, your payment card has been blocked.")
