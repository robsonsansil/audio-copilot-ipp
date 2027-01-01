"""
==========================================================
Audio Copilot 

test_knowledge_service.py

Testes do Serviço da Base de Conhecimento.

Autor: Robson Sanches Silva
Projeto: Audio Copilot 
==========================================================
"""

from pathlib import Path
import json

from ai.repositories.knowledge_repository import (
    KnowledgeRepository,
)
from ai.services.knowledge_service import (
    KnowledgeService,
)


# ==========================================================
# Utilitário
# ==========================================================

def criar_json(path: Path) -> None:

    dados = [
        {
            "id": "dynamic",
            "category": "microphones",
            "title": "Dynamic Microphone",
            "summary": "Resumo do microfone dinâmico.",
            "aliases": [
                "mic dinâmico",
                "microfone dinâmico"
            ],
            "keywords": [
                "dynamic",
                "sm58"
            ],
            "tags": [
                "voz",
                "palco"
            ],
            "related": [
                "sm58"
            ],
            "references": [
                "Shure Documentation"
            ],
            "version": "1.0",
            "priority": 10,
            "content": [
                {
                    "title": "Definição",
                    "text": "Microfones dinâmicos são robustos e ideais para aplicações ao vivo."
                },
                {
                    "title": "Características",
                    "items": [
                        "Dispensa Phantom Power",
                        "Alta resistência",
                        "Ideal para palco"
                    ]
                }
            ]
        },
        {
            "id": "bass",
            "category": "instruments",
            "title": "Electric Bass",
            "summary": "Resumo do contrabaixo.",
            "aliases": [
                "baixo"
            ],
            "keywords": [
                "bass"
            ],
            "tags": [
                "instrumento"
            ],
            "related": [
                "compressor"
            ],
            "references": [
                "Audio Copilot Documentation"
            ],
            "version": "1.0",
            "priority": 50,
            "content": [
                {
                    "title": "Definição",
                    "text": "O contrabaixo fornece a base harmônica da banda."
                },
                {
                    "title": "Características",
                    "items": [
                        "Graves definidos",
                        "Importante para sustentação da música"
                    ]
                }
            ]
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


def criar_service(tmp_path: Path) -> KnowledgeService:

    criar_json(tmp_path / "knowledge.json")

    repository = KnowledgeRepository(tmp_path)

    return KnowledgeService(repository)


# ==========================================================
# Informações gerais
# ==========================================================

def test_count(tmp_path):

    service = criar_service(tmp_path)

    assert service.count() == 2


def test_categories(tmp_path):

    service = criar_service(tmp_path)

    categorias = service.categories()

    assert categorias == [
        "instruments",
        "microphones",
    ]


def test_all(tmp_path):

    service = criar_service(tmp_path)

    assert len(service.all()) == 2


# ==========================================================
# Consultas
# ==========================================================

def test_get(tmp_path):

    service = criar_service(tmp_path)

    item = service.get("dynamic")

    assert item is not None
    assert item.id == "dynamic"


def test_get_not_found(tmp_path):

    service = criar_service(tmp_path)

    assert service.get("abc") is None


def test_by_category(tmp_path):

    service = criar_service(tmp_path)

    itens = service.by_category("microphones")

    assert len(itens) == 1
    assert itens[0].id == "dynamic"


def test_search(tmp_path):

    service = criar_service(tmp_path)

    itens = service.search("sm58")

    assert len(itens) == 1
    assert itens[0].id == "dynamic"


# ==========================================================
# Pesquisa Inteligente
# ==========================================================

def test_find_best_match_exact_title(tmp_path):

    service = criar_service(tmp_path)

    item = service.find_best_match(
        "Dynamic Microphone"
    )

    assert item is not None
    assert item.id == "dynamic"


def test_find_best_match_alias(tmp_path):

    service = criar_service(tmp_path)

    item = service.find_best_match(
        "microfone dinâmico"
    )

    assert item is not None
    assert item.id == "dynamic"


def test_find_best_match_keyword(tmp_path):

    service = criar_service(tmp_path)

    item = service.find_best_match(
        "bass"
    )

    assert item is not None
    assert item.id == "bass"


def test_find_best_match_empty(tmp_path):

    service = criar_service(tmp_path)

    assert service.find_best_match("") is None


def test_find_best_match_not_found(tmp_path):

    service = criar_service(tmp_path)

    assert service.find_best_match("abcdef") is None


# ==========================================================
# Utilidades
# ==========================================================

def test_exists(tmp_path):

    service = criar_service(tmp_path)

    assert service.exists("dynamic")


def test_exists_false(tmp_path):

    service = criar_service(tmp_path)

    assert not service.exists("xxxx")


def test_reload(tmp_path):

    service = criar_service(tmp_path)

    service.reload()

    assert service.count() == 2



