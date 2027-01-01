"""
Tests for console.schema.json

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
    / "console.schema.json"
)


def load_schema() -> dict:
    """Load the console schema."""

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


def test_console_type_enum():
    """The type must be fixed as digital_console."""

    schema = load_schema()

    console_type = schema["properties"]["type"]

    assert console_type["enum"] == [
        "digital_console"
    ]


def test_specs_section_exists():
    """The specs section must exist."""

    schema = load_schema()

    specs = schema["properties"]["specs"]

    assert specs["type"] == "object"

    assert "properties" in specs


def test_specs_properties():
    """Main console specifications."""

    schema = load_schema()

    specs = schema["properties"]["specs"]["properties"]

    expected = {
        "channels",
        "buses",
        "auxes",
        "matrixes",
        "fx_engines",
        "dcas",
        "mute_groups",
        "sample_rate_hz",
        "bit_depth",
        "network_protocols",
        "remote_control",
        "usb_recording",
        "dante_ready",
        "dimensions_mm",
        "weight_kg",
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
        "recommended_environment",
        "recommended_channels",
        "speech_score",
        "music_score",
        "streaming_score",
        "ease_of_use",
        "expandable",
        "supports_offline_editor",
        "supports_scene_management",
        "supports_show_management",
        "supports_remote_mix",
        "supports_multi_track_recording",
        "supports_automatic_gain",
        "supports_auto_mixer",
        "notes",
    }

    assert expected.issubset(knowledge.keys())


def test_schema_disallows_unknown_properties():
    """Unknown properties must not be allowed."""

    schema = load_schema()

    assert schema["additionalProperties"] is False


