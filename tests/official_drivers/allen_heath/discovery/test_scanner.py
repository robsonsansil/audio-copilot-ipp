"""
Audio Copilot

Official Driver Plugin
Allen & Heath

Tests for Scanner.
"""

from src.official_drivers.allen_heath.discovery.scanner import (
    Scanner,
)


def test_scanner_instance() -> None:
    """
    Deve instanciar o scanner.
    """

    scanner = Scanner()

    assert isinstance(
        scanner,
        Scanner,
    )


def test_repr_contains_class_name() -> None:
    """
    O __repr__ deve conter o nome da classe.
    """

    scanner = Scanner()

    representation = repr(scanner)

    assert "Scanner" in representation
