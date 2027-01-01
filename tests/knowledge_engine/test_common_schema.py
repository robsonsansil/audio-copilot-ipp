"""
Tests for common.schema.json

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
    / "common.schema.json"
)


def load_schema() -> dict:
    """Load the common schema."""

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


def test_schema_has_required_metadata():
    """Basic metadata must exist."""

    schema = load_schema()

    assert "$id" in schema
    assert "title" in schema
    assert "description" in schema
    assert "$defs" in schema


def test_schema_defs_exists():
    """The shared definitions section must exist."""

    schema = load_schema()

    assert isinstance(schema["$defs"], dict)


def test_required_shared_definitions():
    """The expected shared definitions must exist."""

    schema = load_schema()

    defs = schema["$defs"]

    expected = {
        "uuid",
        "nonEmptyString",
        "tagList",
        "frequencyRange",
        "dimension3D",
        "coverageAngle",
        "score",
        "rating",
    }

    assert expected.issubset(defs.keys())


def test_uuid_definition():
    """UUID definition."""

    schema = load_schema()

    uuid = schema["$defs"]["uuid"]

    assert uuid["type"] == "string"
    assert uuid["format"] == "uuid"


def test_score_definition():
    """Score definition."""

    schema = load_schema()

    score = schema["$defs"]["score"]

    assert score["type"] == "number"
    assert score["minimum"] == 0
    assert score["maximum"] == 10


def test_rating_definition():
    """Rating definition."""

    schema = load_schema()

    rating = schema["$defs"]["rating"]

    assert rating["type"] == "string"

    assert rating["enum"] == [
        "very_low",
        "low",
        "medium",
        "high",
        "very_high",
    ]


