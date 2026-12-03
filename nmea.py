def ddmm_to_deg(value, hemisphere):
    raw = float(value)
    degrees = int(raw / 100)
    minutes = raw - degrees * 100
    result = degrees + minutes / 60
    if hemisphere == "S" or hemisphere == "W":
        result = -result
    return result

def parse_gga(line):
    parts = line.strip().split(",")
    time = parts[1]
    lat = ddmm_to_deg(parts[2], parts[3])
    lon = ddmm_to_deg(parts[4], parts[5])
    sats = int(parts[7])
    return {"time": time, "lat": lat, "lon": lon, "sats": sats}

def to_seconds(hhmmss):
    hours = int(hhmmss[0:2])
    minutes = int(hhmmss[2:4])
    secs = int(hhmmss[4:6])
    return hours * 3600 + minutes * 60 + secs
