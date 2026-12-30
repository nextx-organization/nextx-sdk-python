from typing import Literal

HrmContractsListStatus = Literal['ACTIVE', 'DRAFT', 'EXPIRED', 'TERMINATED']

HRM_CONTRACTS_LIST_STATUS_VALUES: set[HrmContractsListStatus] = { 'ACTIVE', 'DRAFT', 'EXPIRED', 'TERMINATED',  }

def check_hrm_contracts_list_status(value: str) -> HrmContractsListStatus:
    if value in HRM_CONTRACTS_LIST_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HRM_CONTRACTS_LIST_STATUS_VALUES!r}")
