"""
Testes do CategoryIndex.
"""

from src.knowledge_engine.category_index import CategoryIndex
from src.knowledge_engine.index_entry import IndexEntry


def create_entry(
    entry_id: str = "1",
    category: str = "Microfone",
    model: str = "SM58",
) -> IndexEntry:
    return IndexEntry(
        entry_id=entry_id,
        brand="Shure",
        model=model,
        category=category,
        application="Vocal",
        tags=["dynamic"],
        attributes={},
    )


def test_new_category_index_is_empty():
    index = CategoryIndex()

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.keys() == []


def test_add_entry():
    index = CategoryIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.count_keys() == 1
    assert index.count_entries() == 1


def test_find_existing_category():
    index = CategoryIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("Microfone") == [entry]


def test_find_is_case_insensitive():
    index = CategoryIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("MICROFONE") == [entry]
    assert index.find("microfone") == [entry]
    assert index.find(" Microfone ") == [entry]


def test_multiple_entries_same_category():
    index = CategoryIndex()

    entry1 = create_entry(
        entry_id="1",
        category="Microfone",
        model="SM58",
    )

    entry2 = create_entry(
        entry_id="2",
        category="Microfone",
        model="SM57",
    )

    index.add_entry(entry1)
    index.add_entry(entry2)

    result = index.find("Microfone")

    assert len(result) == 2
    assert entry1 in result
    assert entry2 in result


def test_keys():
    index = CategoryIndex()

    index.add_entry(create_entry(entry_id="1", category="Microfone"))
    index.add_entry(create_entry(entry_id="2", category="Fone"))

    assert index.keys() == ["fone", "microfone"]


def test_count_keys():
    index = CategoryIndex()

    index.add_entry(create_entry(entry_id="1", category="Microfone"))
    index.add_entry(create_entry(entry_id="2", category="Fone"))

    assert index.count_keys() == 2


def test_remove_entry():
    index = CategoryIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.remove_entry(entry) is True

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.find("Microfone") == []


def test_remove_non_existing_entry():
    index = CategoryIndex()

    assert index.remove_entry(create_entry()) is False


def test_unknown_category():
    index = CategoryIndex()

    assert index.find("Unknown") == []


def test_repr():
    index = CategoryIndex()

    assert "CategoryIndex" in repr(index)


