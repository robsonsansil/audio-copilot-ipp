"""
Tests for microphone.schema.json

Audio Copilot
Knowledge Engine
"""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

SCHEMA_FILE = (
    ROOT
    / "src"
    / "knowledge_engine"
    / "schemas"
    / "microphone.schema.json"
)


def load_schema() -> dict:
    """Load the microphone schema."""

    with SCHEMA_FILE.open(encoding="utf-8") as fp:
        return json.load(fp)


def test_schema_file_exists():
    """The schema file must exist."""

    assert SCHEMA_FILE.exists()


def test_schema_is_valid_json():
    """The schema must contain valid JSON."""

    schema = load_schema()

    assert isinstance(schema, dict)


def test_schema_version():
    """The schema must use JSON Schema Draft 2020-12."""

    schema = load_schema()

    assert (
        schema["$schema"]
        == "https://json-schema.org/draft/2020-12/schema"
    )


def test_schema_metadata():
    """Basic metadata must exist."""

    schema = load_schema()

    assert "$id" in schema
    assert "title" in schema
    assert "description" in schema


def test_schema_is_object():
    """The root element must be an object."""

    schema = load_schema()

    assert schema["type"] == "object"


def test_required_fields_exist():
    """Required fields must be declared."""

    schema = load_schema()

    required = set(schema["required"])

    expected = {
        "id",
        "slug",
        "uuid",
        "manufacturer",
        "model",
        "type",
        "category",
        "transducer",
        "polar_pattern",
        "specs",
        "knowledge",
    }

    assert expected.issubset(required)


def test_properties_exist():
    """Main properties must exist."""

    schema = load_schema()

    properties = schema["properties"]

    expected = {
        "id",
        "slug",
        "uuid",
        "manufacturer",
        "model",
        "aliases",
        "type",
        "category",
        "subtype",
        "transducer",
        "polar_pattern",
        "application",
        "tags",
        "specs",
        "knowledge",
    }

    assert expected.issubset(properties.keys())


def test_microphone_type_enum():
    """The type must be fixed as microphone."""

    schema = load_schema()

    type_property = schema["properties"]["type"]

    assert type_property["enum"] == ["microphone"]


def test_transducer_enum():
    """Supported transducer types."""

    schema = load_schema()

    transducer = schema["properties"]["transducer"]

    assert transducer["enum"] == [
        "dynamic",
        "condenser",
        "ribbon",
        "electret",
    ]


def test_polar_pattern_enum():
    """Supported polar patterns."""

    schema = load_schema()

    polar = schema["properties"]["polar_pattern"]

    assert polar["enum"] == [
        "omnidirectional",
        "cardioid",
        "supercardioid",
        "hypercardioid",
        "figure_8",
        "shotgun",
    ]


def test_specs_section_exists():
    """The specs section must exist."""

    schema = load_schema()

    specs = schema["properties"]["specs"]

    assert specs["type"] == "object"

    assert "properties" in specs


def test_knowledge_section_exists():
    """The knowledge section must exist."""

    schema = load_schema()

    knowledge = schema["properties"]["knowledge"]

    assert knowledge["type"] == "object"

    assert "properties" in knowledge


def test_schema_disallows_unknown_properties():
    """Unknown properties must not be allowed."""

    schema = load_schema()

    assert schema["additionalProperties"] is False


