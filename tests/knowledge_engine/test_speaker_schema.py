"""
Tests for speaker.schema.json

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
    / "speaker.schema.json"
)


def load_schema() -> dict:
    """Load the speaker schema."""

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
        "active",
        "tags",
        "specs",
        "knowledge",
    }

    assert expected.issubset(properties.keys())


def test_speaker_type_enum():
    """The type must be fixed as speaker."""

    schema = load_schema()

    speaker_type = schema["properties"]["type"]

    assert speaker_type["enum"] == ["speaker"]


def test_category_enum():
    """Supported speaker categories."""

    schema = load_schema()

    category = schema["properties"]["category"]

    assert category["enum"] == [
        "point_source",
        "line_array",
        "column_array",
        "coaxial",
        "subwoofer",
        "stage_monitor",
        "ceiling",
        "wall",
        "installation",
    ]


def test_active_property():
    """The active property must be boolean."""

    schema = load_schema()

    active = schema["properties"]["active"]

    assert active["type"] == "boolean"


def test_specs_section_exists():
    """The specs section must exist."""

    schema = load_schema()

    specs = schema["properties"]["specs"]

    assert specs["type"] == "object"

    assert "properties" in specs


def test_specs_properties():
    """Main speaker specifications."""

    schema = load_schema()

    specs = schema["properties"]["specs"]["properties"]

    expected = {
        "rms_power_w",
        "peak_power_w",
        "impedance_ohms",
        "max_spl_db",
        "frequency_range_hz",
        "coverage_deg",
        "dimensions_mm",
        "weight_kg",
        "connectors",
    }

    assert expected.issubset(specs.keys())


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
        "feedback_resistance",
        "speech_score",
        "music_score",
        "recommended_environment",
        "recommended_distance_m",
        "recommended_hpf_hz",
        "recommended_lpf_hz",
        "recommended_gain_db",
        "recommended_subwoofer",
        "avoid",
    }

    assert expected.issubset(knowledge.keys())


def test_schema_disallows_unknown_properties():
    """Unknown properties must not be allowed."""

    schema = load_schema()

    assert schema["additionalProperties"] is False


