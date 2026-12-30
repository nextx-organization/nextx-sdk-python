from typing import Literal

SendContractRequestSignOrderMode = Literal['PARALLEL', 'SEQUENTIAL']

SEND_CONTRACT_REQUEST_SIGN_ORDER_MODE_VALUES: set[SendContractRequestSignOrderMode] = { 'PARALLEL', 'SEQUENTIAL',  }

def check_send_contract_request_sign_order_mode(value: str) -> SendContractRequestSignOrderMode:
    if value in SEND_CONTRACT_REQUEST_SIGN_ORDER_MODE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SEND_CONTRACT_REQUEST_SIGN_ORDER_MODE_VALUES!r}")
