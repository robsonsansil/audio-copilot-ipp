from src.live_audio_intelligence.models.assistance_mode import AssistanceMode


def test_monitoring_mode():
    assert AssistanceMode.MONITORING.value == "monitoring"


def test_assisted_mode():
    assert AssistanceMode.ASSISTED.value == "assisted"


def test_sensitive_mode():
    assert AssistanceMode.SENSITIVE.value == "sensitive"


def test_semi_automatic_mode():
    assert AssistanceMode.SEMI_AUTOMATIC.value == "semi_automatic"


def test_automatic_mode():
    assert AssistanceMode.AUTOMATIC.value == "automatic"


def test_enum_contains_five_modes():
    modes = list(AssistanceMode)

    assert len(modes) == 5


def test_enum_order():
    modes = list(AssistanceMode)

    assert modes == [
        AssistanceMode.MONITORING,
        AssistanceMode.ASSISTED,
        AssistanceMode.SENSITIVE,
        AssistanceMode.SEMI_AUTOMATIC,
        AssistanceMode.AUTOMATIC,
    ]


def test_str_returns_value():
    assert str(AssistanceMode.MONITORING) == "monitoring"
    assert str(AssistanceMode.ASSISTED) == "assisted"
    assert str(AssistanceMode.SENSITIVE) == "sensitive"
    assert str(AssistanceMode.SEMI_AUTOMATIC) == "semi_automatic"
    assert str(AssistanceMode.AUTOMATIC) == "automatic"


def test_repr():
    assert repr(AssistanceMode.MONITORING) == "AssistanceMode.MONITORING"
    assert repr(AssistanceMode.ASSISTED) == "AssistanceMode.ASSISTED"
    assert repr(AssistanceMode.SENSITIVE) == "AssistanceMode.SENSITIVE"
    assert (
        repr(AssistanceMode.SEMI_AUTOMATIC)
        == "AssistanceMode.SEMI_AUTOMATIC"
    )
    assert repr(AssistanceMode.AUTOMATIC) == "AssistanceMode.AUTOMATIC"


def test_enum_lookup_by_value():
    assert AssistanceMode("monitoring") is AssistanceMode.MONITORING
    assert AssistanceMode("assisted") is AssistanceMode.ASSISTED
    assert AssistanceMode("sensitive") is AssistanceMode.SENSITIVE
    assert (
        AssistanceMode("semi_automatic")
        is AssistanceMode.SEMI_AUTOMATIC
    )
    assert AssistanceMode("automatic") is AssistanceMode.AUTOMATIC


def test_enum_lookup_by_name():
    assert AssistanceMode["MONITORING"] is AssistanceMode.MONITORING
    assert AssistanceMode["ASSISTED"] is AssistanceMode.ASSISTED
    assert AssistanceMode["SENSITIVE"] is AssistanceMode.SENSITIVE
    assert (
        AssistanceMode["SEMI_AUTOMATIC"]
        is AssistanceMode.SEMI_AUTOMATIC
    )
    assert AssistanceMode["AUTOMATIC"] is AssistanceMode.AUTOMATIC


