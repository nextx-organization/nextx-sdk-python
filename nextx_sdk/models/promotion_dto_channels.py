from typing import Literal

PromotionDtoChannels = Literal['Booking', 'None', 'Package', 'Retail']

PROMOTION_DTO_CHANNELS_VALUES: set[PromotionDtoChannels] = { 'Booking', 'None', 'Package', 'Retail',  }

def check_promotion_dto_channels(value: str) -> PromotionDtoChannels:
    if value in PROMOTION_DTO_CHANNELS_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROMOTION_DTO_CHANNELS_VALUES!r}")
