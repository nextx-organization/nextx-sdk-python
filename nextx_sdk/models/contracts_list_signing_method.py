from typing import Literal

ContractsListSigningMethod = Literal['BkavEcontract', 'FptSign', 'MisaEsign', 'Otp', 'Unset', 'VnptEcontract']

CONTRACTS_LIST_SIGNING_METHOD_VALUES: set[ContractsListSigningMethod] = { 'BkavEcontract', 'FptSign', 'MisaEsign', 'Otp', 'Unset', 'VnptEcontract',  }

def check_contracts_list_signing_method(value: str) -> ContractsListSigningMethod:
    if value in CONTRACTS_LIST_SIGNING_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONTRACTS_LIST_SIGNING_METHOD_VALUES!r}")
