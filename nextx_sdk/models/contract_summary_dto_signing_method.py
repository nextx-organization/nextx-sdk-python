from typing import Literal

ContractSummaryDtoSigningMethod = Literal['BkavEcontract', 'FptSign', 'MisaEsign', 'Otp', 'Unset', 'VnptEcontract']

CONTRACT_SUMMARY_DTO_SIGNING_METHOD_VALUES: set[ContractSummaryDtoSigningMethod] = { 'BkavEcontract', 'FptSign', 'MisaEsign', 'Otp', 'Unset', 'VnptEcontract',  }

def check_contract_summary_dto_signing_method(value: str) -> ContractSummaryDtoSigningMethod:
    if value in CONTRACT_SUMMARY_DTO_SIGNING_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACT_SUMMARY_DTO_SIGNING_METHOD_VALUES!r}")
