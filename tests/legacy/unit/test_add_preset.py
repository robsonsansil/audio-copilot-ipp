"""
Teste de inserção de presets.
"""

from database.models.preset import Preset
from database.repositories.preset_repository import PresetRepository


def main():
    repository = PresetRepository()

    preset = Preset(
        name="Teste GPT",
        category="Teste",
        preset_type="Instrumento",
    )

    repository.add(preset)

    print("Preset inserido com sucesso!")


if __name__ == "__main__":
    main()



