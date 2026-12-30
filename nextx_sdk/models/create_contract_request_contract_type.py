from typing import Literal

CreateContractRequestContractType = Literal['CRM_DEAL', 'GENERIC', 'GYM_MEMBERSHIP', 'HRM_LABOR', 'OPERATOR_SAAS', 'PAYSLIP_ACK']

CREATE_CONTRACT_REQUEST_CONTRACT_TYPE_VALUES: set[CreateContractRequestContractType] = { 'CRM_DEAL', 'GENERIC', 'GYM_MEMBERSHIP', 'HRM_LABOR', 'OPERATOR_SAAS', 'PAYSLIP_ACK',  }

def check_create_contract_request_contract_type(value: str) -> CreateContractRequestContractType:
    if value in CREATE_CONTRACT_REQUEST_CONTRACT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CONTRACT_REQUEST_CONTRACT_TYPE_VALUES!r}")
