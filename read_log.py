from nmea import parse_gga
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
