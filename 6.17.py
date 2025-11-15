time24 = input("Enter time (24-hour format): hh:mm ")

hh, mm = map(int, time24.split(":"))

suffix = "am"
if hh == 0:
    hh12 = 12
elif hh == 12:
    hh12 = 12
    suffix = "pm"
elif hh > 12:
    hh12 = hh - 12
    suffix = "pm"
else:
    hh12 = hh

print(f"Time in 12-hour format: {hh12}:{mm:02d}{suffix}")
