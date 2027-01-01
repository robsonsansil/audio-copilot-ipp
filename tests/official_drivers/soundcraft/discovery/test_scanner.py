"""
Tests

Official Driver Plugin
Soundcraft

Tests for scanner.py
"""

from src.official_drivers.soundcraft.discovery.device_filter import (
    DeviceFilter,
)
from src.official_drivers.soundcraft.discovery.scanner import Scanner


def test_create_scanner():
    scanner = Scanner()

    assert isinstance(scanner, Scanner)


def test_device_filter_property():
    scanner = Scanner()

    assert isinstance(scanner.device_filter, DeviceFilter)


def test_scan_returns_only_soundcraft_devices():
    scanner = Scanner()

    devices = [
        {
            "manufacturer": "Soundcraft",
            "model": "Ui24R",
            "ip": "192.168.0.10",
        },
        {
            "manufacturer": "Behringer",
            "model": "X32",
            "ip": "192.168.0.20",
        },
        {
            "manufacturer": "Soundcraft",
            "model": "Ui16",
            "ip": "192.168.0.30",
        },
    ]

    result = scanner.scan(devices)

    assert len(result) == 2
    assert result[0]["model"] == "Ui24R"
    assert result[1]["model"] == "Ui16"


def test_scan_returns_empty_list():
    scanner = Scanner()

    result = scanner.scan([])

    assert result == []


def test_scan_when_all_devices_are_invalid():
    scanner = Scanner()

    devices = [
        {
            "manufacturer": "Behringer",
            "model": "X32",
        },
        {
            "manufacturer": "Yamaha",
            "model": "TF5",
        },
        {
            "manufacturer": "Allen & Heath",
            "model": "SQ5",
        },
    ]

    result = scanner.scan(devices)

    assert result == []


def test_scan_when_all_devices_are_valid():
    scanner = Scanner()

    devices = [
        {
            "manufacturer": "Soundcraft",
            "model": "Ui12",
        },
        {
            "manufacturer": "Soundcraft",
            "model": "Ui16",
        },
        {
            "manufacturer": "Soundcraft",
            "model": "Ui24",
        },
        {
            "manufacturer": "Soundcraft",
            "model": "Ui24R",
        },
    ]

    result = scanner.scan(devices)

    assert len(result) == 4


def test_scan_accepts_tuple():
    scanner = Scanner()

    devices = (
        {
            "manufacturer": "Soundcraft",
            "model": "Ui24R",
        },
    )

    result = scanner.scan(devices)

    assert len(result) == 1
    assert result[0]["model"] == "Ui24R"


def test_scan_accepts_generator():
    scanner = Scanner()

    devices = (
        {
            "manufacturer": "Soundcraft",
            "model": "Ui16",
        }
        for _ in range(3)
    )

    result = scanner.scan(devices)

    assert len(result) == 3


def test_clear_does_not_raise_exception():
    scanner = Scanner()

    scanner.clear()

    assert isinstance(scanner, Scanner)
