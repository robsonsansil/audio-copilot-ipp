"""
Testes do IndexEntry.
"""

from src.knowledge_engine.index_entry import IndexEntry


def create_entry() -> IndexEntry:
    return IndexEntry(
        entry_id="1",
        brand="Shure",
        model="SM58",
        category="Microfone",
        application="Vocal",
        tags=["dynamic", "vocal"],
        attributes={
            "type": "Dynamic",
            "phantom": False,
        },
    )


def test_create_entry():
    entry = create_entry()

    assert entry.entry_id == "1"
    assert entry.brand == "Shure"
    assert entry.model == "SM58"
    assert entry.category == "Microfone"
    assert entry.application == "Vocal"
    assert entry.tags == ["dynamic", "vocal"]
    assert entry.attributes == {
        "type": "Dynamic",
        "phantom": False,
    }


def test_entry_is_immutable():
    entry = create_entry()

    try:
        entry.brand = "AKG"
        assert False, "IndexEntry deveria ser imutável."
    except AttributeError:
        pass


def test_tags_are_preserved():
    entry = create_entry()

    assert len(entry.tags) == 2
    assert "dynamic" in entry.tags
    assert "vocal" in entry.tags


def test_attributes_are_preserved():
    entry = create_entry()

    assert "type" in entry.attributes
    assert "phantom" in entry.attributes


def test_repr_contains_class_name():
    entry = create_entry()

    assert "IndexEntry" in repr(entry)


