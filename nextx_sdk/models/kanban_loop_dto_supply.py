from typing import Literal

KanbanLoopDtoSupply = Literal['BUY', 'MAKE', 'WAREHOUSE']

KANBAN_LOOP_DTO_SUPPLY_VALUES: set[KanbanLoopDtoSupply] = { 'BUY', 'MAKE', 'WAREHOUSE',  }

def check_kanban_loop_dto_supply(value: str) -> KanbanLoopDtoSupply:
    if value in KANBAN_LOOP_DTO_SUPPLY_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {KANBAN_LOOP_DTO_SUPPLY_VALUES!r}")
