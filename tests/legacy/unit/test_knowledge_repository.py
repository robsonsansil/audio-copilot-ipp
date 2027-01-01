"""
==========================================================
Audio Copilot 

test_knowledge_repository.py

Testes da Base de Conhecimento.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from pathlib import Path
import json

from ai.repositories.knowledge_repository import (
    KnowledgeRepository,
)


# ==========================================================
# Utilitário
# ==========================================================

def criar_json(path: Path) -> None:

    dados = [
        {
            "id": "dynamic",
            "title": "Microfone Dinâmico",
            "category": "microphones",
            "summary": "Resumo do microfone dinâmico.",
            "content": [
                {
                    "title": "Definição",
                    "text": "Microfones dinâmicos utilizam uma cápsula eletromagnética."
                },
                {
                    "title": "Características",
                    "items": [
                        "Alta resistência",
                        "Dispensa Phantom Power",
                        "Ideal para palco"
                    ]
                }
            ],
            "tags": [
                "microfone",
                "palco"
            ],
            "keywords": [
                "dynamic",
                "sm58",
                "voz"
            ],
            "aliases": [
                "mic dinâmico"
            ],
            "related": [
                "sm58"
            ],
            "references": [
                "Soundcraft Ui24R Manual"
            ],
            "version": "1.0",
            "priority": 10
        },
        {
            "id": "condenser",
            "title": "Microfone Condensador",
            "category": "microphones",
            "summary": "Resumo do microfone condensador.",
            "content": [
                {
                    "title": "Definição",
                    "text": "Microfones condensadores possuem maior sensibilidade."
                },
                {
                    "title": "Características",
                    "items": [
                        "Necessita Phantom Power",
                        "Maior resposta de frequência"
                    ]
                }
            ],
            "tags": [
                "estúdio"
            ],
            "keywords": [
                "condensador",
                "phantom"
            ],
            "aliases": [
                "mic condensador"
            ],
            "related": [
                "phantom_power"
            ],
            "references": [
                "Shure Documentation"
            ],
            "version": "1.0",
            "priority": 20
        }
    ]

    path.write_text(
        json.dumps(
            dados,
            indent=4,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )


# ==========================================================
# Testes
# ==========================================================

def test_repository_load(tmp_path):

    criar_json(tmp_path / "microphones.json")

    repo = KnowledgeRepository(tmp_path)

    assert repo.count() == 2


def test_repository_all(tmp_path):

    criar_json(tmp_path / "microphones.json")

    repo = KnowledgeRepository(tmp_path)

    itens = repo.all()

    assert len(itens) == 2


def test_repository_get(tmp_path):

    criar_json(tmp_path / "microphones.json")

    repo = KnowledgeRepository(tmp_path)

    item = repo.get("dynamic")

    assert item is not None
    assert item.id == "dynamic"


def test_repository_get_not_found(tmp_path):

    criar_json(tmp_path / "microphones.json")

    repo = KnowledgeRepository(tmp_path)

    assert repo.get("abc") is None


def test_repository_categories(tmp_path):

    criar_json(tmp_path / "microphones.json")

    repo = KnowledgeRepository(tmp_path)

    categorias = repo.categories()

    assert categorias == ["microphones"]


def test_repository_by_category(tmp_path):

    criar_json(tmp_path / "microphones.json")

    repo = KnowledgeRepository(tmp_path)

    itens = repo.by_category("microphones")

    assert len(itens) == 2


def test_repository_search(tmp_path):

    criar_json(tmp_path / "microphones.json")

    repo = KnowledgeRepository(tmp_path)

    itens = repo.search("phantom")

    assert len(itens) == 2

    ids = {item.id for item in itens}

    assert ids == {
        "dynamic",
        "condenser",
    }


def test_repository_search_empty(tmp_path):

    criar_json(tmp_path / "microphones.json")

    repo = KnowledgeRepository(tmp_path)

    assert repo.search("") == []


def test_repository_reload(tmp_path):

    criar_json(tmp_path / "microphones.json")

    repo = KnowledgeRepository(tmp_path)

    assert repo.count() == 2

    repo.reload()

    assert repo.count() == 2


def test_repository_directory_not_exists(tmp_path):

    pasta = tmp_path / "inexistente"

    repo = KnowledgeRepository(pasta)

    assert repo.count() == 0
    assert repo.all() == []



