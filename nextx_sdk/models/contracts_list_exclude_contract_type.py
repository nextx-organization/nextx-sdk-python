from typing import Literal

ContractsListExcludeContractType = Literal['CRM_DEAL', 'GENERIC', 'GYM_MEMBERSHIP', 'HRM_LABOR', 'OPERATOR_SAAS', 'PAYSLIP_ACK']

CONTRACTS_LIST_EXCLUDE_CONTRACT_TYPE_VALUES: set[ContractsListExcludeContractType] = { 'CRM_DEAL', 'GENERIC', 'GYM_MEMBERSHIP', 'HRM_LABOR', 'OPERATOR_SAAS', 'PAYSLIP_ACK',  }

def check_contracts_list_exclude_contract_type(value: str) -> ContractsListExcludeContractType:
    if value in CONTRACTS_LIST_EXCLUDE_CONTRACT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACTS_LIST_EXCLUDE_CONTRACT_TYPE_VALUES!r}")
