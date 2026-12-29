from typing import Literal

CreateContractRequestReferenceType = Literal['CRM_CONTRACT', 'CRM_DEAL', 'GYM_CONTRACT', 'HRM_LABOR', 'OPERATOR_PLAN', 'SALES_ORDER', 'STANDALONE']

CREATE_CONTRACT_REQUEST_REFERENCE_TYPE_VALUES: set[CreateContractRequestReferenceType] = { 'CRM_CONTRACT', 'CRM_DEAL', 'GYM_CONTRACT', 'HRM_LABOR', 'OPERATOR_PLAN', 'SALES_ORDER', 'STANDALONE',  }

def check_create_contract_request_reference_type(value: str) -> CreateContractRequestReferenceType:
    if value in CREATE_CONTRACT_REQUEST_REFERENCE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CONTRACT_REQUEST_REFERENCE_TYPE_VALUES!r}")
