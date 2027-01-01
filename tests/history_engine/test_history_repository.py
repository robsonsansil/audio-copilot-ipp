"""
Testes do
HistoryRepository.
"""

from history_engine.history_actor import (
    HistoryActor,
)
from history_engine.history_event import (
    HistoryEvent,
)
from history_engine.history_filter import (
    HistoryFilter,
)
from history_engine.history_record import (
    HistoryRecord,
)
from history_engine.history_repository import (
    HistoryRepository,
)


def create_record(
    parameter: str = "gain",
    actor: HistoryActor = (
        HistoryActor.OPERATOR
    ),
    event: HistoryEvent = (
        HistoryEvent.GAIN_CHANGED
    ),
) -> HistoryRecord:
    """
    Cria um registro
    para os testes.
    """

    return (
        HistoryRecord(
            parameter=parameter,
            old_value=10,
            new_value=20,
            origin="CH01",
            destination="Mixer",
            actor=actor,
            event=event,
        )
    )


def test_create_repository() -> None:
    """
    Deve criar um
    repositório vazio.
    """

    repository = (
        HistoryRepository()
    )

    assert (
        repository.total_records
        == 0
    )


def test_is_empty_true() -> None:
    """
    Deve iniciar
    vazio.
    """

    repository = (
        HistoryRepository()
    )

    assert (
        repository.is_empty
        is True
    )


def test_add_record() -> None:
    """
    Deve adicionar um
    registro.
    """

    repository = (
        HistoryRepository()
    )

    repository.add(
        create_record(),
    )

    assert (
        repository.total_records
        == 1
    )


def test_add_many() -> None:
    """
    Deve adicionar
    vários registros.
    """

    repository = (
        HistoryRepository()
    )

    repository.add_many(
        [
            create_record(),
            create_record(
                parameter="mute",
            ),
        ],
    )

    assert (
        repository.total_records
        == 2
    )


def test_first_record() -> None:
    """
    Deve retornar o
    primeiro registro.
    """

    repository = (
        HistoryRepository()
    )

    record = (
        create_record()
    )

    repository.add(
        record,
    )

    assert (
        repository.first
        is record
    )


def test_last_record() -> None:
    """
    Deve retornar o
    último registro.
    """

    repository = (
        HistoryRepository()
    )

    record1 = (
        create_record()
    )

    record2 = (
        create_record(
            parameter="mute",
        )
    )

    repository.add(
        record1,
    )

    repository.add(
        record2,
    )

    assert (
        repository.last
        is record2
    )


def test_find_by_actor() -> None:
    """
    Deve localizar
    pelo responsável.
    """

    repository = (
        HistoryRepository()
    )

    repository.add(
        create_record(
            actor=HistoryActor.OPERATOR,
        )
    )

    repository.add(
        create_record(
            actor=HistoryActor.AI,
        )
    )

    result = (
        repository.find(
            HistoryFilter(
                actor=HistoryActor.AI,
            )
        )
    )

    assert (
        len(
            result
        )
        == 1
    )

    assert (
        result[0].actor
        is HistoryActor.AI
    )


def test_find_by_event() -> None:
    """
    Deve localizar
    pelo evento.
    """

    repository = (
        HistoryRepository()
    )

    repository.add(
        create_record(
            event=HistoryEvent.GAIN_CHANGED,
        )
    )

    repository.add(
        create_record(
            event=HistoryEvent.MUTE_CHANGED,
        )
    )

    result = (
        repository.find(
            HistoryFilter(
                event=HistoryEvent.MUTE_CHANGED,
            )
        )
    )

    assert (
        len(
            result
        )
        == 1
    )


def test_find_by_parameter() -> None:
    """
    Deve localizar
    pelo parâmetro.
    """

    repository = (
        HistoryRepository()
    )

    repository.add(
        create_record(
            parameter="gain",
        )
    )

    repository.add(
        create_record(
            parameter="eq",
        )
    )

    result = (
        repository.find(
            HistoryFilter(
                parameter="eq",
            )
        )
    )

    assert (
        len(
            result
        )
        == 1
    )

    assert (
        result[0].parameter
        == "eq"
    )


def test_find_changed_only() -> None:
    """
    Deve localizar
    apenas registros
    alterados.
    """

    repository = (
        HistoryRepository()
    )

    repository.add(
        create_record(),
    )

    repository.add(
        HistoryRecord(
            parameter="mute",
            old_value=True,
            new_value=True,
            origin="CH02",
            destination="Mixer",
            actor=HistoryActor.OPERATOR,
            event=HistoryEvent.MUTE_CHANGED,
        )
    )

    result = (
        repository.find(
            HistoryFilter(
                changed_only=True,
            )
        )
    )

    assert (
        len(
            result
        )
        == 1
    )


def test_clear() -> None:
    """
    Deve limpar o
    repositório.
    """

    repository = (
        HistoryRepository()
    )

    repository.add(
        create_record(),
    )

    repository.clear()

    assert (
        repository.total_records
        == 0
    )


def test_len() -> None:
    """
    Deve retornar o
    tamanho.
    """

    repository = (
        HistoryRepository()
    )

    repository.add(
        create_record(),
    )

    assert (
        len(
            repository
        )
        == 1
    )


def test_iter() -> None:
    """
    Deve permitir
    iteração.
    """

    repository = (
        HistoryRepository()
    )

    repository.add(
        create_record(),
    )

    total = sum(
        1
        for _
        in repository
    )

    assert (
        total
        == 1
    )


def test_first_empty() -> None:
    """
    Primeiro registro
    vazio deve ser
    None.
    """

    repository = (
        HistoryRepository()
    )

    assert (
        repository.first
        is None
    )


def test_last_empty() -> None:
    """
    Último registro
    vazio deve ser
    None.
    """

    repository = (
        HistoryRepository()
    )

    assert (
        repository.last
        is None
    )


