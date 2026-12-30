from typing import Literal

ContractsListStatus = Literal['CANCELLED', 'DRAFT', 'EXPIRED', 'PARTIALLY_SIGNED', 'REJECTED', 'SENT', 'SIGNED']

CONTRACTS_LIST_STATUS_VALUES: set[ContractsListStatus] = { 'CANCELLED', 'DRAFT', 'EXPIRED', 'PARTIALLY_SIGNED', 'REJECTED', 'SENT', 'SIGNED',  }

def check_contracts_list_status(value: str) -> ContractsListStatus:
    if value in CONTRACTS_LIST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACTS_LIST_STATUS_VALUES!r}")
