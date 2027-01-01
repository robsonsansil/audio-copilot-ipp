"""
Tests for Behringer discovery scanner.
"""

from src.official_drivers.behringer.discovery.scanner import (
    BehringerScanner,
)
from src.official_drivers.behringer.models.console_info import (
    ConsoleInfo,
)


def create_console() -> ConsoleInfo:
    """
    Cria uma ConsoleInfo utilizada pelos testes.
    """

    return ConsoleInfo(
        model="X32",
        ip_address="192.168.0.100",
        online=True,
        discovered=True,
    )


def test_scanner_starts_empty():
    """Scanner deve iniciar vazio."""

    scanner = BehringerScanner()

    assert scanner.count == 0
    assert scanner.scan() == []


def test_add_console():
    """Valida adição de console."""

    scanner = BehringerScanner()
    console = create_console()

    scanner.add_console(console)

    assert scanner.count == 1
    assert scanner.scan() == [console]


def test_add_duplicate_console():
    """Não deve adicionar consoles duplicadas."""

    scanner = BehringerScanner()
    console = create_console()

    scanner.add_console(console)
    scanner.add_console(console)

    assert scanner.count == 1


def test_remove_console():
    """Valida remoção de console."""

    scanner = BehringerScanner()
    console = create_console()

    scanner.add_console(console)
    scanner.remove_console(console)

    assert scanner.count == 0
    assert scanner.scan() == []


def test_remove_nonexistent_console():
    """Remover console inexistente não deve gerar erro."""

    scanner = BehringerScanner()

    scanner.remove_console(create_console())

    assert scanner.count == 0


def test_clear():
    """Valida limpeza da lista."""

    scanner = BehringerScanner()

    scanner.add_console(create_console())
    scanner.add_console(
        ConsoleInfo(
            model="X32 Rack",
            ip_address="192.168.0.101",
        )
    )

    assert scanner.count == 2

    scanner.clear()

    assert scanner.count == 0
    assert scanner.scan() == []


def test_scan_returns_copy():
    """scan() deve retornar uma cópia da lista."""

    scanner = BehringerScanner()
    console = create_console()

    scanner.add_console(console)

    consoles = scanner.scan()
    consoles.clear()

    assert scanner.count == 1
    assert len(scanner.scan()) == 1


def test_count_property():
    """Valida a propriedade count."""

    scanner = BehringerScanner()

    assert scanner.count == 0

    scanner.add_console(create_console())

    assert scanner.count == 1
