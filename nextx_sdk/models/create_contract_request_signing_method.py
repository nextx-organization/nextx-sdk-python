from typing import Literal

CreateContractRequestSigningMethod = Literal['BkavEcontract', 'FptSign', 'MisaEsign', 'Otp', 'Unset', 'VnptEcontract']

CREATE_CONTRACT_REQUEST_SIGNING_METHOD_VALUES: set[CreateContractRequestSigningMethod] = { 'BkavEcontract', 'FptSign', 'MisaEsign', 'Otp', 'Unset', 'VnptEcontract',  }

def check_create_contract_request_signing_method(value: str) -> CreateContractRequestSigningMethod:
    if value in CREATE_CONTRACT_REQUEST_SIGNING_METHOD_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CREATE_CONTRACT_REQUEST_SIGNING_METHOD_VALUES!r}")
