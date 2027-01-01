"""
Testes do TagIndex.
"""

from src.knowledge_engine.index_entry import IndexEntry
from src.knowledge_engine.tag_index import TagIndex


def create_entry(
    entry_id: str = "1",
    tags: list[str] | None = None,
    model: str = "SM58",
) -> IndexEntry:
    if tags is None:
        tags = ["dynamic", "vocal"]

    return IndexEntry(
        entry_id=entry_id,
        brand="Shure",
        model=model,
        category="Microfone",
        application="Vocal",
        tags=tags,
        attributes={},
    )


def test_new_tag_index_is_empty():
    index = TagIndex()

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.keys() == []


def test_add_entry():
    index = TagIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.count_keys() == 2
    assert index.count_entries() == 2


def test_find_existing_tag():
    index = TagIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("dynamic") == [entry]
    assert index.find("vocal") == [entry]


def test_find_is_case_insensitive():
    index = TagIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("DYNAMIC") == [entry]
    assert index.find(" Vocal ") == [entry]


def test_multiple_entries_same_tag():
    index = TagIndex()

    entry1 = create_entry(
        entry_id="1",
        model="SM58",
        tags=["dynamic", "vocal"],
    )

    entry2 = create_entry(
        entry_id="2",
        model="SM57",
        tags=["dynamic", "instrument"],
    )

    index.add_entry(entry1)
    index.add_entry(entry2)

    result = index.find("dynamic")

    assert len(result) == 2
    assert entry1 in result
    assert entry2 in result


def test_keys():
    index = TagIndex()

    index.add_entry(create_entry())

    assert index.keys() == ["dynamic", "vocal"]


def test_count_keys():
    index = TagIndex()

    index.add_entry(create_entry())

    assert index.count_keys() == 2


def test_remove_entry():
    index = TagIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.remove_entry(entry) is True

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.find("dynamic") == []
    assert index.find("vocal") == []


def test_remove_non_existing_entry():
    index = TagIndex()

    assert index.remove_entry(create_entry()) is False


def test_unknown_tag():
    index = TagIndex()

    assert index.find("unknown") == []


def test_repr():
    index = TagIndex()

    assert "TagIndex" in repr(index)


