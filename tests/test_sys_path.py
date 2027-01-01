import sys


def test_show_path() -> None:
    print()
    print("=" * 80)

    for p in sys.path:
        print(p)

    print("=" * 80)

    assert True
