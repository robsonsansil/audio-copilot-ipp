"""
Testes do ApplicationIndex.
"""

from src.knowledge_engine.application_index import ApplicationIndex
from src.knowledge_engine.index_entry import IndexEntry


def create_entry(
    entry_id: str = "1",
    application: str = "Vocal",
    model: str = "SM58",
) -> IndexEntry:
    return IndexEntry(
        entry_id=entry_id,
        brand="Shure",
        model=model,
        category="Microfone",
        application=application,
        tags=["dynamic"],
        attributes={},
    )


def test_new_application_index_is_empty():
    index = ApplicationIndex()

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.keys() == []


def test_add_entry():
    index = ApplicationIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.count_keys() == 1
    assert index.count_entries() == 1


def test_find_existing_application():
    index = ApplicationIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("Vocal") == [entry]


def test_find_is_case_insensitive():
    index = ApplicationIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.find("VOCAL") == [entry]
    assert index.find("vocal") == [entry]
    assert index.find(" Vocal ") == [entry]


def test_multiple_entries_same_application():
    index = ApplicationIndex()

    entry1 = create_entry(
        entry_id="1",
        application="Vocal",
        model="SM58",
    )

    entry2 = create_entry(
        entry_id="2",
        application="Vocal",
        model="Beta58A",
    )

    index.add_entry(entry1)
    index.add_entry(entry2)

    result = index.find("Vocal")

    assert len(result) == 2
    assert entry1 in result
    assert entry2 in result


def test_keys():
    index = ApplicationIndex()

    index.add_entry(create_entry(entry_id="1", application="Vocal"))
    index.add_entry(create_entry(entry_id="2", application="Instrumento"))

    assert index.keys() == ["instrumento", "vocal"]


def test_count_keys():
    index = ApplicationIndex()

    index.add_entry(create_entry(entry_id="1", application="Vocal"))
    index.add_entry(create_entry(entry_id="2", application="Instrumento"))

    assert index.count_keys() == 2


def test_remove_entry():
    index = ApplicationIndex()

    entry = create_entry()

    index.add_entry(entry)

    assert index.remove_entry(entry) is True

    assert index.count_keys() == 0
    assert index.count_entries() == 0
    assert index.find("Vocal") == []


def test_remove_non_existing_entry():
    index = ApplicationIndex()

    assert index.remove_entry(create_entry()) is False


def test_unknown_application():
    index = ApplicationIndex()

    assert index.find("Unknown") == []


def test_repr():
    index = ApplicationIndex()

    assert "ApplicationIndex" in repr(index)


