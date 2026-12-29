from typing import Literal

ContractDtoSigningMethod = Literal['BkavEcontract', 'FptSign', 'MisaEsign', 'Otp', 'Unset', 'VnptEcontract']

CONTRACT_DTO_SIGNING_METHOD_VALUES: set[ContractDtoSigningMethod] = { 'BkavEcontract', 'FptSign', 'MisaEsign', 'Otp', 'Unset', 'VnptEcontract',  }

def check_contract_dto_signing_method(value: str) -> ContractDtoSigningMethod:
    if value in CONTRACT_DTO_SIGNING_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_DTO_SIGNING_METHOD_VALUES!r}")
