from typing import Literal

MrpRunDtoStatus = Literal['DONE', 'FAILED', 'RUNNING']

MRP_RUN_DTO_STATUS_VALUES: set[MrpRunDtoStatus] = { 'DONE', 'FAILED', 'RUNNING',  }

def check_mrp_run_dto_status(value: str) -> MrpRunDtoStatus:
    if value in MRP_RUN_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MRP_RUN_DTO_STATUS_VALUES!r}")
