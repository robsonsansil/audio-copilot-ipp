from pathlib import Path
import json


class KnowledgeRepository:
    """
    Repositório responsável por acessar a Base de Conhecimento
    do Audio Copilot.

    Nesta primeira versão, apenas disponibiliza métodos para
    leitura de arquivos JSON da pasta knowledge.

    Nas próximas etapas (I-081 em diante), este repositório será
    expandido para carregar regras de diagnóstico, recomendações,
    boas práticas e demais conhecimentos utilizados pela Engine.
    """

    def __init__(self, knowledge_path: Path):
        self._knowledge_path = Path(knowledge_path)

    @property
    def knowledge_path(self) -> Path:
        """
        Retorna o diretório da Base de Conhecimento.
        """
        return self._knowledge_path

    def exists(self) -> bool:
        """
        Verifica se a Base de Conhecimento existe.
        """
        return self._knowledge_path.exists()

    def list_files(self) -> list[Path]:
        """
        Lista todos os arquivos JSON da Base de Conhecimento.
        """

        if not self.exists():
            return []

        return sorted(self._knowledge_path.rglob("*.json"))

    def load_json(self, file_path: Path) -> dict:
        """
        Carrega um arquivo JSON.
        """

        with open(file_path, "r", encoding="utf-8") as file:
            return json.load(file)

    def load_all(self) -> list[dict]:
        """
        Carrega todos os arquivos JSON encontrados.
        """

        data = []

        for file in self.list_files():
            data.append(self.load_json(file))

        return data