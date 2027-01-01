"""
Testes do ModelIndex.
"""

from src.knowledge_engine.index_entry import IndexEntry
from src.knowledge_engine.model_index import ModelIndex


def create_entry(
    entry_id: str = "1",
    brand: str = "Shure",
    model: str = "SM58",
) -> IndexEntry:
    return IndexEntry(
        entry_id=entry_id,
        brand=brand,
        model=model,
        category="Microfone",
        application="Vocal",
        tags=["dynamic"],
        attributes={},
    )


def test_new_model_index_is_empty():
    index = ModelIndex()

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.keys() == []


def test_add_entry():
    index = ModelIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.count_keys() == 1
    assert index.count_entries() == 1


def test_find_existing_model():
    index = ModelIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("SM58") == [entry]


def test_find_is_case_insensitive():
    index = ModelIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("SM58") == [entry]
    assert index.find("sm58") == [entry]
    assert index.find(" Sm58 ") == [entry]


def test_multiple_entries_same_model():
    index = ModelIndex()

    entry1 = create_entry(
        entry_id="1",
        brand="Shure",
        model="SM58",
    )

    entry2 = create_entry(
        entry_id="2",
        brand="AKG",
        model="SM58",
    )

    index.add_entry(entry1)
    index.add_entry(entry2)

    result = index.find("SM58")

    assert len(result) == 2
    assert entry1 in result
    assert entry2 in result


def test_keys():
    index = ModelIndex()

    index.add_entry(create_entry(entry_id="1", model="SM58"))
    index.add_entry(create_entry(entry_id="2", model="Beta58A"))

    assert index.keys() == ["beta58a", "sm58"]


def test_count_keys():
    index = ModelIndex()

    index.add_entry(create_entry(entry_id="1", model="SM58"))
    index.add_entry(create_entry(entry_id="2", model="Beta58A"))

    assert index.count_keys() == 2


def test_remove_entry():
    index = ModelIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.remove_entry(entry) is True

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.find("SM58") == []


def test_remove_non_existing_entry():
    index = ModelIndex()

    assert index.remove_entry(create_entry()) is False


def test_unknown_model():
    index = ModelIndex()

    assert index.find("Unknown") == []


def test_repr():
    index = ModelIndex()

    assert "ModelIndex" in repr(index)


