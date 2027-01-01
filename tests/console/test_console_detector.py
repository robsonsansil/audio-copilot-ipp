"""
Testes do ConsoleDetector.
"""

from console.console_detector import (
    ConsoleDetector,
)


def test_create_detector() -> None:
    """
    Deve criar o detector
    corretamente.
    """

    detector = ConsoleDetector()

    assert detector is not None


def test_detect_ui24r() -> None:
    """
    Deve identificar uma
    Soundcraft Ui24R.
    """

    detector = ConsoleDetector()

    snapshot = {
        "model": "Ui24R",
        "manufacturer": "Soundcraft",
    }

    console = detector.detect(
        snapshot,
    )

    assert console is not None

    assert (
        console.name
        == "Ui24R"
    )


def test_detect_ui16() -> None:
    """
    Deve identificar uma
    Soundcraft Ui16.
    """

    detector = ConsoleDetector()

    snapshot = {
        "model": "Ui16",
        "manufacturer": "Soundcraft",
    }

    console = detector.detect(
        snapshot,
    )

    assert console is not None

    assert (
        console.name
        == "Ui16"
    )


def test_detect_unknown_console() -> None:
    """
    Deve retornar None
    para um console
    desconhecido.
    """

    detector = ConsoleDetector()

    snapshot = {
        "model": "ABC123",
        "manufacturer": "Fabricante X",
    }

    console = detector.detect(
        snapshot,
    )

    assert (
        console is None
    )


def test_detect_without_model() -> None:
    """
    Deve retornar None
    quando o modelo não
    estiver disponível.
    """

    detector = ConsoleDetector()

    snapshot = {
        "manufacturer": "Soundcraft",
    }

    console = detector.detect(
        snapshot,
    )

    assert (
        console is None
    )


def test_detect_empty_snapshot() -> None:
    """
    Deve retornar None
    para um Snapshot vazio.
    """

    detector = ConsoleDetector()

    console = detector.detect(
        {},
    )

    assert (
        console is None
    )


def test_detect_none_snapshot() -> None:
    """
    Deve retornar None
    quando receber None.
    """

    detector = ConsoleDetector()

    console = detector.detect(
        None,
    )

    assert (
        console is None
    )


