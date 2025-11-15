# House lighting with three bulbs and two switches

light_switch1 = False   # lights 1 bulb
light_switch2 = False   # lights 2 bulbs

bulbs_on = 0

if light_switch1:
    bulbs_on += 1
if light_switch2:
    bulbs_on += 2

print("Bulbs on:", bulbs_on)
