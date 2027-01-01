"""
Tests for amplifier.schema.json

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
    / "amplifier.schema.json"
)


def load_schema() -> dict:
    """Load the amplifier schema."""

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
        "tags",
        "specs",
        "knowledge",
    }

    assert expected.issubset(properties.keys())


def test_amplifier_type_enum():
    """The type must be fixed as power_amplifier."""

    schema = load_schema()

    amplifier_type = schema["properties"]["type"]

    assert amplifier_type["enum"] == [
        "power_amplifier"
    ]


def test_specs_section_exists():
    """The specs section must exist."""

    schema = load_schema()

    specs = schema["properties"]["specs"]

    assert specs["type"] == "object"

    assert "properties" in specs


def test_specs_properties():
    """Main amplifier specifications."""

    schema = load_schema()

    specs = schema["properties"]["specs"]["properties"]

    expected = {
        "channels",
        "class",
        "power_8ohm_w",
        "power_4ohm_w",
        "power_2ohm_w",
        "bridge_power_w",
        "frequency_response_hz",
        "signal_to_noise_db",
        "damping_factor",
        "input_sensitivity_v",
        "input_connectors",
        "output_connectors",
        "dimensions_mm",
        "weight_kg",
    }

    assert expected.issubset(specs.keys())


def test_amplifier_class_enum():
    """Supported amplifier classes."""

    schema = load_schema()

    amplifier_class = (
        schema["properties"]["specs"]["properties"]["class"]
    )

    assert amplifier_class["enum"] == [
        "A",
        "AB",
        "D",
        "H",
        "TD",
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
        "recommended_environment",
        "recommended_speakers",
        "recommended_impedance_ohms",
        "bridge_supported",
        "parallel_supported",
        "limiter",
        "fan_cooling",
        "speech_score",
        "music_score",
        "reliability_score",
        "notes",
    }

    assert expected.issubset(knowledge.keys())


def test_schema_disallows_unknown_properties():
    """Unknown properties must not be allowed."""

    schema = load_schema()

    assert schema["additionalProperties"] is False


