#This also contains aditional code for learning purposes other than the Title program
raw = "Alpha Rover"
print(f"[{raw}]")
print(f"[{raw.strip()}]")
print(raw.strip().lower())
print(raw.strip().upper())
print(raw.strip().replace(" ", "_"))
print("Rover" in raw)
packet = "T:25;H:60;B:78"
fields = packet.split(";")
print(fields)
key, value = 0, 0
for field in fields:
    key, value = field.split(":")
    print(key, "->", value)
print(key, value)


details = "gps_coordinates:13, 58, 70; motor currents:0.9"
details = details.split(";")
for i in details:
    key, value = i.split(":")
    print(details)
    print(key, "->", value)