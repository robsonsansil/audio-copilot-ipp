"""
Testes do BaseRepository.
"""

from __future__ import annotations

import json
from pathlib import Path

from knowledge_engine.repository.base_repository import BaseRepository


def test_repository_initialization(tmp_path: Path) -> None:
    """
    Deve inicializar corretamente o caminho da biblioteca.
    """
    repository = BaseRepository(tmp_path)

    assert repository.library_path == tmp_path


def test_exists_returns_true_for_existing_file(tmp_path: Path) -> None:
    """
    Deve retornar True quando o arquivo existir.
    """
    file = tmp_path / "test.json"
    file.write_text("{}", encoding="utf-8")

    repository = BaseRepository(tmp_path)

    assert repository.exists("test.json") is True


def test_exists_returns_false_for_missing_file(tmp_path: Path) -> None:
    """
    Deve retornar False para arquivo inexistente.
    """
    repository = BaseRepository(tmp_path)

    assert repository.exists("missing.json") is False


def test_save_creates_json_file(tmp_path: Path) -> None:
    """
    Deve criar um arquivo JSON.
    """
    repository = BaseRepository(tmp_path)

    data = {
        "brand": "Shure",
        "model": "SM58"
    }

    repository.save("microphones.json", data)

    file = tmp_path / "microphones.json"

    assert file.exists()


def test_load_returns_saved_data(tmp_path: Path) -> None:
    """
    Deve carregar corretamente um JSON salvo.
    """
    repository = BaseRepository(tmp_path)

    expected = {
        "brand": "Shure",
        "model": "SM58"
    }

    repository.save("microphones.json", expected)

    loaded = repository.load("microphones.json")

    assert loaded == expected


def test_update_overwrites_existing_file(tmp_path: Path) -> None:
    """
    Deve sobrescrever o conteúdo existente.
    """
    repository = BaseRepository(tmp_path)

    repository.save(
        "microphones.json",
        {"brand": "Shure"}
    )

    repository.update(
        "microphones.json",
        {"brand": "Sennheiser"}
    )

    loaded = repository.load("microphones.json")

    assert loaded["brand"] == "Sennheiser"


def test_delete_removes_file(tmp_path: Path) -> None:
    """
    Deve remover um arquivo existente.
    """
    repository = BaseRepository(tmp_path)

    repository.save(
        "microphones.json",
        {}
    )

    repository.delete("microphones.json")

    assert not repository.exists("microphones.json")


def test_reload_returns_latest_content(tmp_path: Path) -> None:
    """
    Deve recarregar o conteúdo do arquivo.
    """
    repository = BaseRepository(tmp_path)

    file = tmp_path / "microphones.json"

    file.write_text(
        json.dumps({"brand": "Shure"}),
        encoding="utf-8"
    )

    loaded = repository.reload("microphones.json")

    assert loaded["brand"] == "Shure"


def test_list_files_returns_json_files(tmp_path: Path) -> None:
    """
    Deve listar todos os arquivos JSON.
    """
    repository = BaseRepository(tmp_path)

    repository.save("a.json", {})
    repository.save("b.json", {})
    repository.save("folder/c.json", {})

    files = repository.list_files()

    names = sorted(file.name for file in files)

    assert names == [
        "a.json",
        "b.json",
        "c.json"
    ]


def test_resolve_returns_absolute_path(tmp_path: Path) -> None:
    """
    Deve resolver corretamente caminhos relativos.
    """
    repository = BaseRepository(tmp_path)

    resolved = repository._resolve("microphones.json")

    assert resolved == tmp_path / "microphones.json"


