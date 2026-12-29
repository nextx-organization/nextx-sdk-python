from typing import Literal

ContractDtoReferenceType = Literal['CRM_CONTRACT', 'CRM_DEAL', 'GYM_CONTRACT', 'HRM_LABOR', 'OPERATOR_PLAN', 'SALES_ORDER', 'STANDALONE']

CONTRACT_DTO_REFERENCE_TYPE_VALUES: set[ContractDtoReferenceType] = { 'CRM_CONTRACT', 'CRM_DEAL', 'GYM_CONTRACT', 'HRM_LABOR', 'OPERATOR_PLAN', 'SALES_ORDER', 'STANDALONE',  }

def check_contract_dto_reference_type(value: str) -> ContractDtoReferenceType:
    if value in CONTRACT_DTO_REFERENCE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_DTO_REFERENCE_TYPE_VALUES!r}")
