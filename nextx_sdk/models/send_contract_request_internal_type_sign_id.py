from typing import Literal

SendContractRequestInternalTypeSignId = Literal[8, 9]

SEND_CONTRACT_REQUEST_INTERNAL_TYPE_SIGN_ID_VALUES: set[SendContractRequestInternalTypeSignId] = { 8, 9,  }

def check_send_contract_request_internal_type_sign_id(value: int) -> SendContractRequestInternalTypeSignId:
    if value in SEND_CONTRACT_REQUEST_INTERNAL_TYPE_SIGN_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SEND_CONTRACT_REQUEST_INTERNAL_TYPE_SIGN_ID_VALUES!r}")
