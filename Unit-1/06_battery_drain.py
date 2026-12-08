battery = 100
minutes = 0
while battery > 20:
    battery -= 7
    minutes += 1
print(f"Low battery alert {minutes} minutes ({battery})%")

battery = 100
minutes = 0
while battery > 20:
    battery -= 7
    minutes += 1
    print(f" {minutes:2d} minute  -> battery {battery}%")
print("Alert")

while True:
    test = input("Enter battery %(0 - 100): ")
    value = float(test)
    if 0 <= value <= 100:
        break
    print("Out of range, try again")
print("accepted: ", value)

value = 10
while True:
    print(value)
    value -= 1
    if value == 0:
        break
print("Take off")