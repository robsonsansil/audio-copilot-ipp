"""
Testes do BrandIndex.
"""

from src.knowledge_engine.brand_index import BrandIndex
from src.knowledge_engine.index_entry import IndexEntry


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


def test_new_brand_index_is_empty():
    index = BrandIndex()

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.keys() == []


def test_add_entry():
    index = BrandIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.count_keys() == 1
    assert index.count_entries() == 1


def test_find_existing_brand():
    index = BrandIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("Shure") == [entry]


def test_find_is_case_insensitive():
    index = BrandIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("SHURE") == [entry]
    assert index.find("shure") == [entry]
    assert index.find(" Shure ") == [entry]


def test_multiple_entries_same_brand():
    index = BrandIndex()

    entry1 = create_entry(
        entry_id="1",
        model="SM58",
    )

    entry2 = create_entry(
        entry_id="2",
        model="Beta58A",
    )

    index.add_entry(entry1)
    index.add_entry(entry2)

    result = index.find("Shure")

    assert len(result) == 2
    assert entry1 in result
    assert entry2 in result


def test_keys():
    index = BrandIndex()

    index.add_entry(create_entry(entry_id="1", brand="Shure"))
    index.add_entry(create_entry(entry_id="2", brand="AKG"))

    assert index.keys() == ["akg", "shure"]


def test_count_keys():
    index = BrandIndex()

    index.add_entry(create_entry(entry_id="1", brand="Shure"))
    index.add_entry(create_entry(entry_id="2", brand="AKG"))

    assert index.count_keys() == 2


def test_remove_entry():
    index = BrandIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.remove_entry(entry) is True

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.find("Shure") == []


def test_remove_non_existing_entry():
    index = BrandIndex()

    assert index.remove_entry(create_entry()) is False


def test_unknown_brand():
    index = BrandIndex()

    assert index.find("Unknown") == []


def test_repr():
    index = BrandIndex()

    assert "BrandIndex" in repr(index)


