from typing import Literal

HeldStockDtoState = Literal['BLOCKED', 'IN_WORKSHOP', 'PENDING']

HELD_STOCK_DTO_STATE_VALUES: set[HeldStockDtoState] = { 'BLOCKED', 'IN_WORKSHOP', 'PENDING',  }

def check_held_stock_dto_state(value: str) -> HeldStockDtoState:
    if value in HELD_STOCK_DTO_STATE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HELD_STOCK_DTO_STATE_VALUES!r}")
