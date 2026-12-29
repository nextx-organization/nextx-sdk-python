from typing import Literal

ContractSummaryDtoContractType = Literal['CRM_DEAL', 'GENERIC', 'GYM_MEMBERSHIP', 'HRM_LABOR', 'OPERATOR_SAAS', 'PAYSLIP_ACK']

CONTRACT_SUMMARY_DTO_CONTRACT_TYPE_VALUES: set[ContractSummaryDtoContractType] = { 'CRM_DEAL', 'GENERIC', 'GYM_MEMBERSHIP', 'HRM_LABOR', 'OPERATOR_SAAS', 'PAYSLIP_ACK',  }

def check_contract_summary_dto_contract_type(value: str) -> ContractSummaryDtoContractType:
    if value in CONTRACT_SUMMARY_DTO_CONTRACT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_SUMMARY_DTO_CONTRACT_TYPE_VALUES!r}")
