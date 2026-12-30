#!/usr/bin/env python3
"""
Audio Copilot

Verifica arquivos do projeto procurando possíveis textos
corrompidos (mojibake UTF-8).

Esta ferramenta NÃO altera arquivos.

Uso
----
python tools/check_encoding.py
"""

from __future__ import annotations

from pathlib import Path

ROOTS = (
    "src",
    "tests",
)

EXTENSIONS = {
    ".py",
}

IGNORE_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".idea",
    ".vscode",
}

# Caracteres que normalmente aparecem quando um texto UTF-8
# foi interpretado como Latin-1/CP1252.
SUSPICIOUS_CHARS = {
    "Ã",
    "Â",
    "â",
    "ð",
    "�",
}


def iter_files():
    """
    Percorre todos os arquivos Python.
    """
    for root in ROOTS:

        root_path = Path(root)

        if not root_path.exists():
            continue

        for path in root_path.rglob("*"):

            if not path.is_file():
                continue

            if path.suffix.lower() not in EXTENSIONS:
                continue

            if any(
                part in IGNORE_DIRS
                for part in path.parts
            ):
                continue

            yield path


def find_suspicious(text: str) -> set[str]:
    """
    Retorna os caracteres suspeitos encontrados.
    """
    return {
        ch
        for ch in text
        if ch in SUSPICIOUS_CHARS
    }


def scan_file(path: Path):
    """
    Analisa um arquivo.

    Returns
    -------
    list[tuple[int, str]]
        (linha, conteúdo)
    """

    try:
        lines = path.read_text(
            encoding="utf-8",
            errors="ignore",
        ).splitlines()

    except Exception:
        return []

    matches = []

    for number, line in enumerate(
        lines,
        start=1,
    ):

        chars = find_suspicious(line)

        if chars:

            matches.append(
                (
                    number,
                    "".join(
                        sorted(chars)
                    ),
                    line.rstrip(),
                )
            )

    return matches


def main() -> None:

    total_files = 0
    suspicious_files = 0
    suspicious_lines = 0

    print()
    print("=" * 80)
    print("Verificando possíveis problemas de codificação...")
    print("=" * 80)
    print()

    for file in iter_files():

        total_files += 1

        matches = scan_file(file)

        if not matches:
            continue

        suspicious_files += 1
        suspicious_lines += len(matches)

        print(file)

        for line, chars, text in matches:

            print(
                f"  Linha {line:4d} | {chars}"
            )
            print(
                f"      {text}"
            )

        print()

    print("=" * 80)
    print(
        f"Arquivos analisados : {total_files}"
    )
    print(
        f"Arquivos suspeitos  : {suspicious_files}"
    )
    print(
        f"Linhas suspeitas    : {suspicious_lines}"
    )
    print("=" * 80)


if __name__ == "__main__":
    main()