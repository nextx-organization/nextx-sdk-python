from typing import Literal

ContractDtoContractType = Literal['CRM_DEAL', 'GENERIC', 'GYM_MEMBERSHIP', 'HRM_LABOR', 'OPERATOR_SAAS', 'PAYSLIP_ACK']

CONTRACT_DTO_CONTRACT_TYPE_VALUES: set[ContractDtoContractType] = { 'CRM_DEAL', 'GENERIC', 'GYM_MEMBERSHIP', 'HRM_LABOR', 'OPERATOR_SAAS', 'PAYSLIP_ACK',  }

def check_contract_dto_contract_type(value: str) -> ContractDtoContractType:
    if value in CONTRACT_DTO_CONTRACT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_DTO_CONTRACT_TYPE_VALUES!r}")
