from typing import Literal

MrpRunDtoTrigger = Literal['AUTO', 'MANUAL']

MRP_RUN_DTO_TRIGGER_VALUES: set[MrpRunDtoTrigger] = { 'AUTO', 'MANUAL',  }

def check_mrp_run_dto_trigger(value: str) -> MrpRunDtoTrigger:
    if value in MRP_RUN_DTO_TRIGGER_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MRP_RUN_DTO_TRIGGER_VALUES!r}")
