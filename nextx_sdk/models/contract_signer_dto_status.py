from typing import Literal

ContractSignerDtoStatus = Literal['EXPIRED', 'PENDING', 'REJECTED', 'SIGNED', 'VIEWED']

CONTRACT_SIGNER_DTO_STATUS_VALUES: set[ContractSignerDtoStatus] = { 'EXPIRED', 'PENDING', 'REJECTED', 'SIGNED', 'VIEWED',  }

def check_contract_signer_dto_status(value: str) -> ContractSignerDtoStatus:
    if value in CONTRACT_SIGNER_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_SIGNER_DTO_STATUS_VALUES!r}")
