"""
Testes do AttributeIndex.
"""

from src.knowledge_engine.attribute_index import AttributeIndex
from src.knowledge_engine.index_entry import IndexEntry


def create_entry(
    entry_id: str = "1",
    attributes: dict | None = None,
    model: str = "SM58",
) -> IndexEntry:
    if attributes is None:
        attributes = {
            "polar_pattern": "Cardioid",
            "phantom": False,
        }

    return IndexEntry(
        entry_id=entry_id,
        brand="Shure",
        model=model,
        category="Microfone",
        application="Vocal",
        tags=["dynamic"],
        attributes=attributes,
    )


def test_new_attribute_index_is_empty():
    index = AttributeIndex()

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.keys() == []


def test_add_entry():
    index = AttributeIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.count_keys() == 2
    assert index.count_entries() == 2


def test_find_existing_attribute():
    index = AttributeIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("polar_pattern") == [entry]
    assert index.find("phantom") == [entry]


def test_find_is_case_insensitive():
    index = AttributeIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("POLAR_PATTERN") == [entry]
    assert index.find(" Phantom ") == [entry]


def test_multiple_entries_same_attribute():
    index = AttributeIndex()

    entry1 = create_entry(
        entry_id="1",
        model="SM58",
        attributes={
            "polar_pattern": "Cardioid",
            "phantom": False,
        },
    )

    entry2 = create_entry(
        entry_id="2",
        model="SM57",
        attributes={
            "polar_pattern": "Supercardioid",
            "impedance": 300,
        },
    )

    index.add_entry(entry1)
    index.add_entry(entry2)

    result = index.find("polar_pattern")

    assert len(result) == 2
    assert entry1 in result
    assert entry2 in result


def test_keys():
    index = AttributeIndex()

    index.add_entry(create_entry())

    assert index.keys() == ["phantom", "polar_pattern"]


def test_count_keys():
    index = AttributeIndex()

    index.add_entry(create_entry())

    assert index.count_keys() == 2


def test_remove_entry():
    index = AttributeIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.remove_entry(entry) is True

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.find("polar_pattern") == []
    assert index.find("phantom") == []


def test_remove_non_existing_entry():
    index = AttributeIndex()

    assert index.remove_entry(create_entry()) is False


def test_unknown_attribute():
    index = AttributeIndex()

    assert index.find("connector") == []


def test_repr():
    index = AttributeIndex()

    assert "AttributeIndex" in repr(index)


