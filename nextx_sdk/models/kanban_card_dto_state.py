from typing import Literal

KanbanCardDtoState = Literal['EMPTY', 'FULL', 'REPLENISHING']

KANBAN_CARD_DTO_STATE_VALUES: set[KanbanCardDtoState] = { 'EMPTY', 'FULL', 'REPLENISHING',  }

def check_kanban_card_dto_state(value: str) -> KanbanCardDtoState:
    if value in KANBAN_CARD_DTO_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {KANBAN_CARD_DTO_STATE_VALUES!r}")
