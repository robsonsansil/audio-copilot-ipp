#!/usr/bin/env python3
"""
Audio Copilot

Mostra uma prévia de possíveis textos corrompidos
(mojibake UTF-8) encontrados no projeto.

Diferente do check_encoding.py, esta ferramenta
exibe apenas uma quantidade limitada de arquivos
para facilitar a inspeção manual.

Uso
---
python tools/preview_encoding.py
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

# Sequências clássicas de mojibake.
BAD_PATTERNS = (
    "Ã§",
    "Ã£",
    "Ã¡",
    "Ãà",
    "Ã¢",
    "Ãä",
    "Ãé",
    "Ãê",
    "Ãè",
    "Ãë",
    "Ãí",
    "Ãì",
    "Ãî",
    "Ãï",
    "Ãó",
    "Ãò",
    "Ãô",
    "Ãõ",
    "Ãö",
    "Ãú",
    "Ãù",
    "Ãû",
    "Ãü",
    "Ã±",
    "Â ",
    "Â:",
    "Â;",
    "Â,",
    "Â.",
    "Â(",
    "Â)",
    "Â[",
    "Â]",
    "Â%",
    "â€œ",
    "â€\x9d",
    "â€™",
    "â€“",
    "â€”",
    "ðŸ",
)

# Número máximo de arquivos mostrados.
MAX_FILES = 20


def iter_files():
    """
    Percorre os arquivos Python do projeto.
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


def scan_file(
    path: Path,
) -> list[tuple[int, str, str]]:
    """
    Retorna as linhas suspeitas.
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

        for pattern in BAD_PATTERNS:

            if pattern in line:

                matches.append(
                    (
                        number,
                        pattern,
                        line.rstrip(),
                    )
                )

                break

    return matches


def main() -> None:

    analyzed = 0
    shown = 0

    print()
    print("=" * 80)
    print("Prévia dos possíveis problemas de codificação")
    print("=" * 80)
    print()

    for file in iter_files():

        analyzed += 1

        matches = scan_file(file)

        if not matches:
            continue

        shown += 1

        print(file)

        for line, pattern, text in matches:

            print(
                f"  Linha {line:4d} | {pattern}"
            )

            print(
                f"      {text}"
            )

        print()

        if shown >= MAX_FILES:

            print(
                "... saída limitada ..."
            )
            print()

            break

    print("=" * 80)
    print(
        f"Arquivos analisados : {analyzed}"
    )
    print(
        f"Arquivos exibidos   : {shown}"
    )
    print("=" * 80)


if __name__ == "__main__":
    main()