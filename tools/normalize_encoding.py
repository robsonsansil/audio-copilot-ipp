#!/usr/bin/env python3
"""
Audio Copilot

Normaliza automaticamente arquivos com texto corrompido
(mojibake UTF-8 interpretado como Latin-1).

Uso
----

Somente visualizar:

    python tools/normalize_encoding.py

Aplicar alterações:

    python tools/normalize_encoding.py --apply

Aplicar criando backup:

    python tools/normalize_encoding.py --apply --backup
"""

from __future__ import annotations

import argparse
from pathlib import Path

ROOTS = (
    "src",
    "tests",
)

EXTENSIONS = {
    ".py",
    ".md",
    ".txt",
    ".json",
    ".yaml",
    ".yml",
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

BAD_PATTERNS = (
    "Ã",
    "Â",
    "â€",
    "â€™",
    "â€œ",
    "â€\x9d",
    "â€“",
    "â€”",
    "ðŸ",
)


def iter_files():
    """
    Percorre todos os arquivos suportados.
    """
    for root in ROOTS:

        root_path = Path(root)

        if not root_path.exists():
            continue

        for file in root_path.rglob("*"):

            if not file.is_file():
                continue

            if file.suffix.lower() not in EXTENSIONS:
                continue

            if any(
                part in IGNORE_DIRS
                for part in file.parts
            ):
                continue

            yield file


def looks_corrupted(
    text: str,
) -> bool:
    """
    Verifica se existem padrões típicos
    de mojibake.
    """
    return any(
        pattern in text
        for pattern in BAD_PATTERNS
    )


def fix_text(
    text: str,
) -> str | None:
    """
    Reconstrói UTF-8 a partir de texto
    interpretado como Latin-1.
    """
    try:
        fixed = (
            text
            .encode("latin1")
            .decode("utf-8")
        )

    except (
        UnicodeEncodeError,
        UnicodeDecodeError,
    ):
        return None

    if fixed == text:
        return None

    return fixed


def main() -> None:

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--apply",
        action="store_true",
        help="Grava os arquivos corrigidos.",
    )

    parser.add_argument(
        "--backup",
        action="store_true",
        help="Cria um arquivo .bak antes da alteração.",
    )

    args = parser.parse_args()

    total = 0
    corrected = 0
    failed = 0

    print()
    print("=" * 80)
    print("Normalizando codificação...")
    print("=" * 80)
    print()

    for file in iter_files():

        total += 1

        try:
            original = file.read_text(
                encoding="utf-8-sig",
            )

        except Exception:
            continue

        if not looks_corrupted(original):
            continue

        fixed = fix_text(original)

        if fixed is None:

            failed += 1

            print(f"[FAIL] {file}")

            continue

        corrected += 1

        if args.apply:

            if args.backup:

                backup = file.with_suffix(
                    file.suffix + ".bak"
                )

                backup.write_text(
                    original,
                    encoding="utf-8",
                    newline="\n",
                )

            file.write_text(
                fixed,
                encoding="utf-8",
                newline="\n",
            )

            print(f"[FIX ] {file}")

        else:

            print(f"[OK  ] {file}")

    print()
    print("=" * 80)
    print(f"Arquivos analisados : {total}")
    print(f"Arquivos corrigíveis: {corrected}")
    print(f"Falhas             : {failed}")
    print("=" * 80)

    if not args.apply:

        print()
        print("Nenhum arquivo foi alterado.")
        print("Execute:")
        print()
        print("    python tools/normalize_encoding.py --apply")


if __name__ == "__main__":
    main()