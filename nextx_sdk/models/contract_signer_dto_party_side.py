from typing import Literal

ContractSignerDtoPartySide = Literal['A', 'B', 'UNKNOWN', 'WITNESS']

CONTRACT_SIGNER_DTO_PARTY_SIDE_VALUES: set[ContractSignerDtoPartySide] = { 'A', 'B', 'UNKNOWN', 'WITNESS',  }

def check_contract_signer_dto_party_side(value: str) -> ContractSignerDtoPartySide:
    if value in CONTRACT_SIGNER_DTO_PARTY_SIDE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_SIGNER_DTO_PARTY_SIDE_VALUES!r}")
