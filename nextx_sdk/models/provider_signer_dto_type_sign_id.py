from typing import Literal

ProviderSignerDtoTypeSignId = Literal[1, 10, 11, 12, 14, 15]

PROVIDER_SIGNER_DTO_TYPE_SIGN_ID_VALUES: set[ProviderSignerDtoTypeSignId] = { 1, 10, 11, 12, 14, 15,  }

def check_provider_signer_dto_type_sign_id(value: int) -> ProviderSignerDtoTypeSignId:
    if value in PROVIDER_SIGNER_DTO_TYPE_SIGN_ID_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROVIDER_SIGNER_DTO_TYPE_SIGN_ID_VALUES!r}")
