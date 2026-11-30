"""
Audio Copilot IPP

Validação da estrutura do projeto.
"""

from pathlib import Path


class SystemValidator:
    """Verifica se a estrutura mínima do projeto está correta."""

    def __init__(self):

        # Raiz do projeto
        self.project_root = Path(__file__).resolve().parents[2]

        # Pastas obrigatórias
        self.required_directories = [
            "config",
            "database",
            "logs",
            "profiles",
            "captures",
        ]

    def validate(self):
        """Valida se todas as pastas obrigatórias existem."""

        print("Verificando estrutura do projeto...\n")

        success = True

        for directory in self.required_directories:

            path = self.project_root / directory

            if path.exists() and path.is_dir():
                print(f"✓ {directory}")
            else:
                print(f"✗ {directory}")
                success = False

        return success