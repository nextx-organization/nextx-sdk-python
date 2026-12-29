from typing import Literal

ContractSummaryDtoStatus = Literal['CANCELLED', 'DRAFT', 'EXPIRED', 'PARTIALLY_SIGNED', 'REJECTED', 'SENT', 'SIGNED']

CONTRACT_SUMMARY_DTO_STATUS_VALUES: set[ContractSummaryDtoStatus] = { 'CANCELLED', 'DRAFT', 'EXPIRED', 'PARTIALLY_SIGNED', 'REJECTED', 'SENT', 'SIGNED',  }

def check_contract_summary_dto_status(value: str) -> ContractSummaryDtoStatus:
    if value in CONTRACT_SUMMARY_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_SUMMARY_DTO_STATUS_VALUES!r}")
