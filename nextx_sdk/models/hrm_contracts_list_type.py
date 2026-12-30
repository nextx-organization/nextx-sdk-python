from typing import Literal

HrmContractsListType = Literal['HD1', 'HD2', 'HD3', 'HD4']

HRM_CONTRACTS_LIST_TYPE_VALUES: set[HrmContractsListType] = { 'HD1', 'HD2', 'HD3', 'HD4',  }

def check_hrm_contracts_list_type(value: str) -> HrmContractsListType:
    if value in HRM_CONTRACTS_LIST_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {HRM_CONTRACTS_LIST_TYPE_VALUES!r}")
