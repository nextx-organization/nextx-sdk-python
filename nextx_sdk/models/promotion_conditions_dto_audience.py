from typing import Literal

PromotionConditionsDtoAudience = Literal['All', 'CustomerGroup', 'NewCustomer', 'Tier']

PROMOTION_CONDITIONS_DTO_AUDIENCE_VALUES: set[PromotionConditionsDtoAudience] = { 'All', 'CustomerGroup', 'NewCustomer', 'Tier',  }

def check_promotion_conditions_dto_audience(value: str) -> PromotionConditionsDtoAudience:
    if value in PROMOTION_CONDITIONS_DTO_AUDIENCE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROMOTION_CONDITIONS_DTO_AUDIENCE_VALUES!r}")
