THRESHOLD = 70.0


def average(values):
    return sum(values) / len(values)


def is_alert(value):
    return value > THRESHOLD


readings = [62, 84, 71]
print("threshold:", THRESHOLD)
print("average:", average(readings))
for r in readings:
    print(r, "->", "ALERT" if is_alert(r) else "ok")

print("__name__ inside main.py is:", __name__)

print(is_alert(85))
print(is_alert(85))
print(is_alert(85))

THRESHOLD = 30.0
print("my THRESHOLD is", THRESHOLD)
print("is_alert950 says", is_alert(50))