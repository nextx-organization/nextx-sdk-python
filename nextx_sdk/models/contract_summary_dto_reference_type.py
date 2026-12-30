from typing import Literal

ContractSummaryDtoReferenceType = Literal['CRM_CONTRACT', 'CRM_DEAL', 'GYM_CONTRACT', 'HRM_LABOR', 'OPERATOR_PLAN', 'SALES_ORDER', 'STANDALONE']

CONTRACT_SUMMARY_DTO_REFERENCE_TYPE_VALUES: set[ContractSummaryDtoReferenceType] = { 'CRM_CONTRACT', 'CRM_DEAL', 'GYM_CONTRACT', 'HRM_LABOR', 'OPERATOR_PLAN', 'SALES_ORDER', 'STANDALONE',  }

def check_contract_summary_dto_reference_type(value: str) -> ContractSummaryDtoReferenceType:
    if value in CONTRACT_SUMMARY_DTO_REFERENCE_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_SUMMARY_DTO_REFERENCE_TYPE_VALUES!r}")
