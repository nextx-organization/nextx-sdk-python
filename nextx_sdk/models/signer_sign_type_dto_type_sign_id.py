from typing import Literal

SignerSignTypeDtoTypeSignId = Literal[1, 10, 11, 12, 14, 15]

SIGNER_SIGN_TYPE_DTO_TYPE_SIGN_ID_VALUES: set[SignerSignTypeDtoTypeSignId] = { 1, 10, 11, 12, 14, 15,  }

def check_signer_sign_type_dto_type_sign_id(value: int) -> SignerSignTypeDtoTypeSignId:
    if value in SIGNER_SIGN_TYPE_DTO_TYPE_SIGN_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SIGNER_SIGN_TYPE_DTO_TYPE_SIGN_ID_VALUES!r}")
