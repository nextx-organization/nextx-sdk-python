from typing import Literal

PromotionBenefitDtoBenefitType = Literal['Amount', 'BonusHours', 'FixedPrice', 'Percent']

PROMOTION_BENEFIT_DTO_BENEFIT_TYPE_VALUES: set[PromotionBenefitDtoBenefitType] = { 'Amount', 'BonusHours', 'FixedPrice', 'Percent',  }

def check_promotion_benefit_dto_benefit_type(value: str) -> PromotionBenefitDtoBenefitType:
    if value in PROMOTION_BENEFIT_DTO_BENEFIT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROMOTION_BENEFIT_DTO_BENEFIT_TYPE_VALUES!r}")
