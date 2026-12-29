from typing import Literal

ContractDtoStatus = Literal['CANCELLED', 'DRAFT', 'EXPIRED', 'PARTIALLY_SIGNED', 'REJECTED', 'SENT', 'SIGNED']

CONTRACT_DTO_STATUS_VALUES: set[ContractDtoStatus] = { 'CANCELLED', 'DRAFT', 'EXPIRED', 'PARTIALLY_SIGNED', 'REJECTED', 'SENT', 'SIGNED',  }

def check_contract_dto_status(value: str) -> ContractDtoStatus:
    if value in CONTRACT_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_DTO_STATUS_VALUES!r}")
