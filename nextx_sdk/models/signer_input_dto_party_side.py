from typing import Literal

SignerInputDtoPartySide = Literal['A', 'B', 'WITNESS']

SIGNER_INPUT_DTO_PARTY_SIDE_VALUES: set[SignerInputDtoPartySide] = { 'A', 'B', 'WITNESS',  }

def check_signer_input_dto_party_side(value: str) -> SignerInputDtoPartySide:
    if value in SIGNER_INPUT_DTO_PARTY_SIDE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIGNER_INPUT_DTO_PARTY_SIDE_VALUES!r}")
