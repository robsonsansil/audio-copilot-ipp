import sys

print("=" * 80)
print(__name__)
print(__package__)
print(sys.path)
print("=" * 80)

import src


def test_ok():
    assert True
