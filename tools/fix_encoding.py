#!/usr/bin/env python3
"""
Audio Copilot

Ferramenta para corrigir arquivos com texto corrompido
(mojibake UTF-8 interpretado como Latin-1/CP1252).

Exemplos
--------

Verificar arquivos corrigíveis:

    python tools/fix_encoding.py

Corrigir arquivos:

    python tools/fix_encoding.py --apply

Corrigir criando backup:

    python tools/fix_encoding.py --apply --backup
"""

from __future__ import annotations

import argparse
from pathlib import Path

EXTENSIONS = {
    ".py",
    ".json",
    ".md",
    ".txt",
    ".yml",
    ".yaml",
}

IGNORE_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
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


def iter_files(root: Path):
    """
    Percorre todos os arquivos válidos.
    """
    for path in root.rglob("*"):

        if not path.is_file():
            continue

        if path.suffix.lower() not in EXTENSIONS:
            continue

        if any(part in IGNORE_DIRS for part in path.parts):
            continue

        yield path


def corruption_score(text: str) -> int:
    """
    Retorna uma pontuação baseada na quantidade de
    padrões típicos de mojibake encontrados.
    """
    return sum(
        text.count(pattern)
        for pattern in BAD_PATTERNS
    )


def looks_corrupted(text: str) -> bool:
    """
    Verifica rapidamente se o texto parece corrompido.
    """
    return corruption_score(text) > 0


def try_fix(text: str) -> str | None:
    """
    Tenta reconstruir o texto original.

    A correção somente é aceita quando reduz a
    quantidade de padrões suspeitos.
    """
    try:
        fixed = text.encode(
            "latin1",
        ).decode(
            "utf-8",
        )

    except (
        UnicodeEncodeError,
        UnicodeDecodeError,
    ):
        return None

    if fixed == text:
        return None

    before = corruption_score(text)
    after = corruption_score(fixed)

    if after >= before:
        return None

    return fixed


def main() -> None:

    parser = argparse.ArgumentParser(
        description=(
            "Corrige automaticamente "
            "arquivos com mojibake."
        ),
    )

    parser.add_argument(
        "--apply",
        action="store_true",
        help="Grava as alterações.",
    )

    parser.add_argument(
        "--backup",
        action="store_true",
        help="Cria um arquivo .bak antes da alteração.",
    )

    args = parser.parse_args()

    analyzed = 0
    fixable = 0

    for file in iter_files(Path(".")):

        analyzed += 1

        try:
            text = file.read_text(
                encoding="utf-8",
            )

        except Exception:
            continue

        if not looks_corrupted(text):
            continue

        fixed = try_fix(text)

        if fixed is None:
            print(f"[SKIP] {file}")
            continue

        before = corruption_score(text)
        after = corruption_score(fixed)

        print(
            f"[FIX ] {file} "
            f"({before} -> {after})"
        )

        fixable += 1

        if not args.apply:
            continue

        if args.backup:

            backup = file.with_suffix(
                file.suffix + ".bak",
            )

            backup.write_text(
                text,
                encoding="utf-8",
                newline="\n",
            )

        file.write_text(
            fixed,
            encoding="utf-8",
            newline="\n",
        )

    print()
    print("=" * 72)
    print(f"Arquivos analisados : {analyzed}")
    print(f"Arquivos corrigíveis: {fixable}")
    print("=" * 72)

    if not args.apply:

        print()
        print(
            "Nenhum arquivo foi alterado."
        )

        print(
            "Execute novamente com:"
        )

        print()

        print(
            "    python tools/fix_encoding.py --apply"
        )


if __name__ == "__main__":
    main()