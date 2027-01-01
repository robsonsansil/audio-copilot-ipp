"""
Testes da classe BaseIndex.
"""

from src.knowledge_engine.base_index import BaseIndex
from src.knowledge_engine.index_entry import IndexEntry


class DummyIndex(BaseIndex):
    """
    Implementação simples utilizada apenas para testes.
    """

    def extract_keys(self, entry: IndexEntry) -> list[str]:
        return [entry.brand]


def create_entry(brand: str = "Shure") -> IndexEntry:
    return IndexEntry(
        entry_id="1",
        brand=brand,
        model="SM58",
        category="Microfone",
        application="Vocal",
        tags=["dynamic"],
        attributes={},
    )


def test_new_index_is_empty():
    index = DummyIndex()

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.keys() == []


def test_add_entry():
    index = DummyIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.count_keys() == 1
    assert index.count_entries() == 1


def test_find_existing_key():
    index = DummyIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("Shure") == [entry]


def test_find_is_case_insensitive():
    index = DummyIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("SHURE") == [entry]
    assert index.find("shure") == [entry]
    assert index.find(" Shure ") == [entry]


def test_multiple_entries_same_key():
    index = DummyIndex()

    entry1 = create_entry("Shure")

    entry2 = IndexEntry(
        entry_id="2",
        brand="Shure",
        model="Beta58A",
        category="Microfone",
        application="Vocal",
        tags=["dynamic"],
        attributes={},
    )

    index.add_entry(entry1)
    index.add_entry(entry2)

    result = index.find("shure")

    assert len(result) == 2
    assert entry1 in result
    assert entry2 in result


def test_keys():
    index = DummyIndex()

    index.add_entry(create_entry("Shure"))
    index.add_entry(create_entry("AKG"))

    assert index.keys() == ["akg", "shure"]


def test_count_keys():
    index = DummyIndex()

    index.add_entry(create_entry("Shure"))
    index.add_entry(create_entry("AKG"))

    assert index.count_keys() == 2


def test_remove_entry():
    index = DummyIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.remove_entry(entry) is True

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.find("shure") == []


def test_remove_non_existing_entry():
    index = DummyIndex()

    assert index.remove_entry(create_entry()) is False


def test_unknown_key():
    index = DummyIndex()

    assert index.find("unknown") == []


def test_clear():
    index = DummyIndex()

    index.add_entry(create_entry("Shure"))
    index.add_entry(create_entry("AKG"))

    index.clear()

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.keys() == []


def test_repr():
    index = DummyIndex()

    text = repr(index)

    assert "DummyIndex" in text


