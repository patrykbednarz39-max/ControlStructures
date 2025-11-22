import time

seconds = int(input("Enter seconds to count down from: "))

while seconds > 0:
    if seconds == 5:
        print("five")
    elif seconds == 4:
        print("four")
    elif seconds == 3:
        print("three")
    elif seconds == 2:
        print("two")
    elif seconds == 1:
        print("one")
    else:
        print(seconds)
    
    time.sleep(1)
    seconds -= 1

print("Time's up!")