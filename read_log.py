from nmea import parse_gga, to_seconds
from nav import distance_m, bearing_deg

fixes = []
file = open("gps_log.txt")
for line in file:
    fix = parse_gga(line)
    fixes.append(fix)

first = fixes[0]
last = fixes[-1]
d = distance_m(first["lat"], first["lon"], last["lat"], last["lon"])
print(round(d, 1), "meters")

seconds = to_seconds(last["time"]) - to_seconds(first["time"])
speed = d / seconds
print(round(speed, 2), "m/s")
print(round(speed * 1.94, 1), "knots")

course = bearing_deg(first["lat"], first["lon"], last["lat"], last["lon"])
print(round(course), "degrees")

for i in range(1, len(fixes)):
    prev = fixes[i - 1]
    curr = fixes[i]
    leg_d = distance_m(prev["lat"], prev["lon"], curr["lat"], curr["lon"])
    leg_c = bearing_deg(prev["lat"], prev["lon"], curr["lat"], curr["lon"])
    print("leg", i, round(leg_d, 1), "m", round(leg_c), "deg")
