from typing import Literal

PromotionDtoStatus = Literal['Active', 'Paused']

PROMOTION_DTO_STATUS_VALUES: set[PromotionDtoStatus] = { 'Active', 'Paused',  }

def check_promotion_dto_status(value: str) -> PromotionDtoStatus:
    if value in PROMOTION_DTO_STATUS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROMOTION_DTO_STATUS_VALUES!r}")
