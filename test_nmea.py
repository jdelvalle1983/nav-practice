import pytest
from nmea import ddmm_to_deg, parse_gga, to_seconds

SAMPLE = "$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47\n"


def test_to_seconds():
    assert to_seconds("091559") == 33359

def test_minute_rollover():
    assert to_seconds("091601") - to_seconds("091559") == 2

def test_parse_gga():
    fix = parse_gga(SAMPLE)
    assert fix["time"] == "123519"
    assert fix["lat"] == pytest.approx(48.1173)
    assert fix["lon"] == pytest.approx(11.516667, rel=1e-6)
    assert fix["sats"] == 8

def test_ddmm_north():
    assert ddmm_to_deg("4807.038", "N") == pytest.approx(48.1173)

def test_ddmm_west_is_negative():
    assert ddmm_to_deg("08019.200", "W") == pytest.approx(-80.32)
