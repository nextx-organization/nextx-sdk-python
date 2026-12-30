from typing import Literal

ContractsListReferenceType = Literal['CRM_CONTRACT', 'CRM_DEAL', 'GYM_CONTRACT', 'HRM_LABOR', 'OPERATOR_PLAN', 'SALES_ORDER', 'STANDALONE']

CONTRACTS_LIST_REFERENCE_TYPE_VALUES: set[ContractsListReferenceType] = { 'CRM_CONTRACT', 'CRM_DEAL', 'GYM_CONTRACT', 'HRM_LABOR', 'OPERATOR_PLAN', 'SALES_ORDER', 'STANDALONE',  }

def check_contracts_list_reference_type(value: str) -> ContractsListReferenceType:
    if value in CONTRACTS_LIST_REFERENCE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACTS_LIST_REFERENCE_TYPE_VALUES!r}")
