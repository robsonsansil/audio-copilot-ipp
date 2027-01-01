"""
Audio Copilot 
Teste do Template Service
"""

from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

from enums.template_category import TemplateCategory
from services.template_service import TemplateService


def main():

    service = TemplateService()

    print("=" * 60)
    print("TESTE 1 - TODOS OS TEMPLATES")
    print("=" * 60)

    templates = service.get_all()

    print(f"Quantidade: {len(templates)}")

    for template in templates:
        print(f"- {template.name}")

    print()

    print("=" * 60)
    print("TESTE 2 - PESQUISA")
    print("=" * 60)

    resultado = service.search("igreja")

    print(f"Encontrados: {len(resultado)}")

    for template in resultado:
        print(f"- {template.name}")

    print()

    print("=" * 60)
    print("TESTE 3 - CATEGORIA")
    print("=" * 60)

    resultado = service.get_by_category(
        TemplateCategory.PROJECT
    )

    print(f"Encontrados: {len(resultado)}")

    for template in resultado:
        print(f"- {template.name}")

    print()

    print("=" * 60)
    print("TESTE 4 - BUSCA POR ID")
    print("=" * 60)

    template = service.get_by_id("conference")

    if template:
        print(f"Nome: {template.name}")
    else:
        print("Template não encontrado.")


if __name__ == "__main__":
    main()



