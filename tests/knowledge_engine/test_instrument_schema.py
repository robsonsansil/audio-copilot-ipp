"""
Tests for instrument.schema.json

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
    / "instrument.schema.json"
)


def load_schema() -> dict:
    """Load the instrument schema."""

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
        "family",
        "model",
        "category",
        "type",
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
        "family",
        "model",
        "aliases",
        "category",
        "type",
        "tags",
        "specs",
        "knowledge",
    }

    assert expected.issubset(properties.keys())


def test_category_enum():
    """Supported instrument categories."""

    schema = load_schema()

    categories = schema["properties"]["category"]

    assert categories["enum"] == [
        "guitar",
        "bass",
        "keyboard",
        "electronic_drums",
        "cajon",
    ]


def test_specs_section_exists():
    """The specs section must exist."""

    schema = load_schema()

    specs = schema["properties"]["specs"]

    assert specs["type"] == "object"

    assert "properties" in specs


def test_specs_properties():
    """Main instrument specifications."""

    schema = load_schema()

    specs = schema["properties"]["specs"]["properties"]

    expected = {
        "pickup_type",
        "output_level",
        "stereo_output",
        "balanced_output",
        "phantom_required",
        "frequency_range_hz",
        "dimensions_mm",
        "weight_kg",
    }

    assert expected.issubset(specs.keys())


def test_pickup_type_enum():
    """Supported pickup types."""

    schema = load_schema()

    pickup = (
        schema["properties"]["specs"]["properties"]["pickup_type"]
    )

    assert pickup["enum"] == [
        "passive",
        "active",
        "piezo",
        "magnetic",
        "humbucker",
        "single_coil",
        "active_preamp",
        "line_output",
        None,
    ]


def test_output_level_enum():
    """Supported output levels."""

    schema = load_schema()

    output = (
        schema["properties"]["specs"]["properties"]["output_level"]
    )

    assert output["enum"] == [
        "instrument",
        "line",
        None,
    ]


def test_knowledge_section_exists():
    """The knowledge section must exist."""

    schema = load_schema()

    knowledge = schema["properties"]["knowledge"]

    assert knowledge["type"] == "object"

    assert "properties" in knowledge


def test_knowledge_properties():
    """Knowledge properties."""

    schema = load_schema()

    knowledge = schema["properties"]["knowledge"]["properties"]

    expected = {
        "recommended_di",
        "recommended_input",
        "recommended_hpf_hz",
        "recommended_lpf_hz",
        "recommended_gain_db",
        "recommended_environment",
        "speech_score",
        "music_score",
        "difficulty_level",
        "notes",
    }

    assert expected.issubset(knowledge.keys())


def test_recommended_input_enum():
    """Supported mixer inputs."""

    schema = load_schema()

    mixer_input = (
        schema["properties"]["knowledge"]["properties"]["recommended_input"]
    )

    assert mixer_input["enum"] == [
        "mic",
        "line",
        "hi_z",
    ]


def test_difficulty_level_enum():
    """Supported difficulty levels."""

    schema = load_schema()

    difficulty = (
        schema["properties"]["knowledge"]["properties"]["difficulty_level"]
    )

    assert difficulty["enum"] == [
        "beginner",
        "intermediate",
        "advanced",
    ]


def test_schema_disallows_unknown_properties():
    """Unknown properties must not be allowed."""

    schema = load_schema()

    assert schema["additionalProperties"] is False


