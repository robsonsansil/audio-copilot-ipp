"""
Audio Copilot 
Teste do Storage Initializer
"""

from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

from storage.storage_initializer import StorageInitializer
from utils.app_paths import AppPaths


def test_initialize():

    print("=" * 60)
    print("STORAGE INITIALIZER")
    print("=" * 60)
    print()

    StorageInitializer.initialize()

    print("✔ Estrutura inicializada.")
    print()

    print("=" * 60)
    print("DIRETÓRIOS")
    print("=" * 60)

    for directory in AppPaths.all_directories():

        status = "OK" if directory.exists() else "ERRO"

        print(f"[{status}] {directory}")

    print()

    print("=" * 60)
    print("ARQUIVOS")
    print("=" * 60)

    files = [
        AppPaths.APP_CONFIG,
        AppPaths.UI_CONFIG,
        AppPaths.AUDIO_CONFIG,
        AppPaths.DATABASE,
    ]

    for file in files:

        status = "OK" if file.exists() else "ERRO"

        print(f"[{status}] {file}")

    print()
    print("=" * 60)
    print("TESTE FINALIZADO")
    print("=" * 60)


def main():

    test_initialize()


if __name__ == "__main__":
    main()



