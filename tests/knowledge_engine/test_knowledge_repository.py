"""
Testes do KnowledgeRepository.
"""

from __future__ import annotations

from pathlib import Path

from knowledge_engine.repository.knowledge_repository import KnowledgeRepository


def _create_json(repository: KnowledgeRepository, path: str) -> None:
    """
    Cria um JSON de teste.
    """
    repository.save(
        path,
        [
            {
                "id": "001",
                "brand": "Teste",
                "model": "Modelo"
            }
        ]
    )


def test_repository_initialization(tmp_path: Path) -> None:
    """
    Deve inicializar corretamente o repositório.
    """
    repository = KnowledgeRepository(tmp_path)

    assert repository.library_path == tmp_path


def test_load_microphones(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(repository, "microphones.json")

    data = repository.load_microphones()

    assert len(data) == 1
    assert data[0]["brand"] == "Teste"


def test_load_speakers(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(repository, "speakers.json")

    data = repository.load_speakers()

    assert len(data) == 1


def test_load_consoles(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(repository, "consoles.json")

    data = repository.load_consoles()

    assert len(data) == 1


def test_load_amplifiers(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(repository, "amplifiers.json")

    data = repository.load_amplifiers()

    assert len(data) == 1


def test_load_acoustic_guitars(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(
        repository,
        "instruments/guitars/acoustic_guitars.json"
    )

    data = repository.load_acoustic_guitars()

    assert len(data) == 1


def test_load_electric_guitars(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(
        repository,
        "instruments/guitars/electric_guitars.json"
    )

    data = repository.load_electric_guitars()

    assert len(data) == 1


def test_load_keyboards(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(
        repository,
        "instruments/guitars/keyboards.json"
    )

    data = repository.load_keyboards()

    assert len(data) == 1


def test_load_basses(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(
        repository,
        "instruments/strings/basses.json"
    )

    data = repository.load_basses()

    assert len(data) == 1


def test_load_cajons(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(
        repository,
        "instruments/percussion/cajons.json"
    )

    data = repository.load_cajons()

    assert len(data) == 1


def test_load_electronic_drums(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(
        repository,
        "instruments/percussion/electronic_drums.json"
    )

    data = repository.load_electronic_drums()

    assert len(data) == 1


def test_load_category(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    _create_json(repository, "custom.json")

    data = repository.load_category("custom.json")

    assert len(data) == 1


def test_save_category(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    repository.save_category(
        "custom.json",
        [{"brand": "Audio Copilot"}]
    )

    data = repository.load_category("custom.json")

    assert data[0]["brand"] == "Audio Copilot"


def test_update_category(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    repository.save_category(
        "custom.json",
        [{"brand": "A"}]
    )

    repository.update_category(
        "custom.json",
        [{"brand": "B"}]
    )

    data = repository.load_category("custom.json")

    assert data[0]["brand"] == "B"


def test_delete_category(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    repository.save_category(
        "custom.json",
        []
    )

    repository.delete_category("custom.json")

    assert repository.exists("custom.json") is False


def test_list_categories(tmp_path: Path) -> None:
    repository = KnowledgeRepository(tmp_path)

    repository.save("microphones.json", [])
    repository.save("speakers.json", [])
    repository.save("consoles.json", [])

    files = repository.list_categories()

    names = sorted(file.name for file in files)

    assert names == [
        "consoles.json",
        "microphones.json",
        "speakers.json",
    ]


