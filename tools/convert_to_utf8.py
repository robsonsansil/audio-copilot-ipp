"""
Audio Copilot

Converte automaticamente todos os arquivos de texto do projeto
para UTF-8.

O script:

- percorre src/, tests/, docs/, scripts/, tools/
- detecta UTF-8 automaticamente
- tenta Windows-1252
- tenta Latin-1
- converte apenas quando necessário
- preserva caracteres acentuados
- mostra um relatório final

Autor: Audio Copilot
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DIRECTORIES = (
    "src",
    "tests",
    "docs",
    "scripts",
    "tools",
)

EXTENSIONS = {
    ".py",
    ".md",
    ".txt",
    ".rst",
    ".toml",
    ".ini",
    ".cfg",
    ".json",
    ".yaml",
    ".yml",
}


def detect_encoding(data: bytes) -> str | None:
    """
    Detecta a codificação do arquivo.

    Prioridade:

    1) UTF-8
    2) Windows-1252
    3) Latin-1
    """

    for encoding in (
        "utf-8",
        "cp1252",
        "latin-1",
    ):
        try:
            data.decode(encoding)
            return encoding
        except UnicodeDecodeError:
            pass

    return None


def convert_file(path: Path) -> str:
    """
    Converte um arquivo para UTF-8.

    Returns
    -------
    str
        utf8
        converted
        skipped
        failed
    """

    raw = path.read_bytes()

    encoding = detect_encoding(raw)

    if encoding is None:
        return "failed"

    if encoding == "utf-8":
        return "utf8"

    text = raw.decode(encoding)

    path.write_text(
        text,
        encoding="utf-8",
        newline="\n",
    )

    return "converted"


def iter_files():
    """
    Percorre todos os arquivos do projeto.
    """

    for directory in DIRECTORIES:

        root = ROOT / directory

        if not root.exists():
            continue

        for file in root.rglob("*"):

            if file.suffix.lower() in EXTENSIONS:
                yield file


def main() -> None:

    utf8 = 0
    converted = 0
    failed = 0

    print("=" * 70)
    print("Audio Copilot - UTF-8 Converter")
    print("=" * 70)

    for file in iter_files():

        status = convert_file(file)

        if status == "utf8":
            utf8 += 1

        elif status == "converted":
            converted += 1
            print(f"[CONVERTED] {file}")

        else:
            failed += 1
            print(f"[FAILED]    {file}")

    print()
    print("=" * 70)
    print(f"Already UTF-8 : {utf8}")
    print(f"Converted     : {converted}")
    print(f"Failed        : {failed}")
    print("=" * 70)


if __name__ == "__main__":
    main()