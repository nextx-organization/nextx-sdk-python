from typing import Literal

HeldStockDtoResult = Literal['DOWNGRADED', 'FAILED', 'PASSED']

HELD_STOCK_DTO_RESULT_VALUES: set[HeldStockDtoResult] = { 'DOWNGRADED', 'FAILED', 'PASSED',  }

def check_held_stock_dto_result(value: str) -> HeldStockDtoResult:
    if value in HELD_STOCK_DTO_RESULT_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HELD_STOCK_DTO_RESULT_VALUES!r}")
