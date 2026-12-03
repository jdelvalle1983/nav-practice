from nmea import parse_gga, to_seconds
from nav import distance_m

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
