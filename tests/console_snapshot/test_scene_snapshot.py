"""
Audio Copilot

Testes do
SceneSnapshot.
"""

from datetime import (
    datetime,
)

from console_snapshot.scene_snapshot import (
    SceneSnapshot,
)


def test_default_scene_id() -> None:
    """
    Deve iniciar com
    identificador
    igual a zero.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.scene_id
        == 0
    )


def test_default_name() -> None:
    """
    Deve iniciar sem
    nome.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.name
        == ""
    )


def test_default_description() -> None:
    """
    Deve iniciar sem
    descrição.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.description
        == ""
    )


def test_default_author() -> None:
    """
    Deve iniciar sem
    autor.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.author
        == ""
    )


def test_default_created_at() -> None:
    """
    Deve iniciar sem
    data de
    criação.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.created_at
        is None
    )


def test_default_modified_at() -> None:
    """
    Deve iniciar sem
    data de
    alteração.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.modified_at
        is None
    )


def test_default_active() -> None:
    """
    Deve iniciar
    inativa.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.active
        is False
    )


def test_default_locked() -> None:
    """
    Deve iniciar
    desbloqueada.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.locked
        is False
    )


def test_default_parameters() -> None:
    """
    Deve iniciar sem
    parâmetros.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.parameters
        == {}
    )


def test_default_channels() -> None:
    """
    Deve iniciar sem
    canais.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.channels
        == {}
    )


def test_default_buses() -> None:
    """
    Deve iniciar sem
    buses.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.buses
        == {}
    )


def test_default_fx() -> None:
    """
    Deve iniciar sem
    FX.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.fx
        == {}
    )


def test_default_routing() -> None:
    """
    Deve iniciar sem
    roteamento.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.routing
        == {}
    )


def test_default_metadata() -> None:
    """
    Deve iniciar sem
    metadados.
    """

    scene = (
        SceneSnapshot()
    )

    assert (
        scene.metadata
        == {}
    )


def test_custom_values() -> None:
    """
    Deve aceitar
    valores
    personalizados.
    """

    created = (
        datetime.now()
    )

    modified = (
        datetime.now()
    )

    scene = (
        SceneSnapshot(
            scene_id=3,
            name="Culto Domingo",
            description="Cena principal",
            author="Robson",
            created_at=created,
            modified_at=modified,
            active=True,
            locked=True,
            parameters={
                "tempo": 120,
            },
            channels={
                "CH01": True,
            },
            buses={
                "Bus1": True,
            },
            fx={
                "FX1": True,
            },
            routing={
                "LR": True,
            },
            metadata={
                "version": 2,
            },
        )
    )

    assert (
        scene.scene_id
        == 3
    )

    assert (
        scene.name
        == "Culto Domingo"
    )

    assert (
        scene.description
        == "Cena principal"
    )

    assert (
        scene.author
        == "Robson"
    )

    assert (
        scene.created_at
        == created
    )

    assert (
        scene.modified_at
        == modified
    )

    assert (
        scene.active
        is True
    )

    assert (
        scene.locked
        is True
    )

    assert (
        scene.parameters
        == {
            "tempo": 120,
        }
    )

    assert (
        scene.channels
        == {
            "CH01": True,
        }
    )

    assert (
        scene.buses
        == {
            "Bus1": True,
        }
    )

    assert (
        scene.fx
        == {
            "FX1": True,
        }
    )

    assert (
        scene.routing
        == {
            "LR": True,
        }
    )

    assert (
        scene.metadata
        == {
            "version": 2,
        }
    )


def test_reset() -> None:
    """
    Deve restaurar os
    valores padrão.
    """

    scene = (
        SceneSnapshot(
            scene_id=5,
            name="Teste",
            description="Descrição",
            author="Admin",
            created_at=datetime.now(),
            modified_at=datetime.now(),
            active=True,
            locked=True,
        )
    )

    scene.parameters[
        "gain"
    ] = 3

    scene.channels[
        "CH01"
    ] = True

    scene.buses[
        "Bus1"
    ] = True

    scene.fx[
        "FX1"
    ] = True

    scene.routing[
        "LR"
    ] = True

    scene.metadata[
        "test"
    ] = True

    scene.reset()

    assert (
        scene.scene_id
        == 5
    )

    assert (
        scene.name
        == ""
    )

    assert (
        scene.description
        == ""
    )

    assert (
        scene.author
        == ""
    )

    assert (
        scene.created_at
        is None
    )

    assert (
        scene.modified_at
        is None
    )

    assert (
        scene.active
        is False
    )

    assert (
        scene.locked
        is False
    )

    assert (
        scene.parameters
        == {}
    )

    assert (
        scene.channels
        == {}
    )

    assert (
        scene.buses
        == {}
    )

    assert (
        scene.fx
        == {}
    )

    assert (
        scene.routing
        == {}
    )

    assert (
        scene.metadata
        == {}
    )


def test_instance() -> None:
    """
    Deve criar uma
    instância válida.
    """

    scene = (
        SceneSnapshot()
    )

    assert isinstance(
        scene,
        SceneSnapshot,
    )


