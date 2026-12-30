from typing import Literal

PromotionBenefitDtoAppliesTo = Literal['CourtOnly', 'WholeOrder']

PROMOTION_BENEFIT_DTO_APPLIES_TO_VALUES: set[PromotionBenefitDtoAppliesTo] = { 'CourtOnly', 'WholeOrder',  }

def check_promotion_benefit_dto_applies_to(value: str) -> PromotionBenefitDtoAppliesTo:
    if value in PROMOTION_BENEFIT_DTO_APPLIES_TO_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {PROMOTION_BENEFIT_DTO_APPLIES_TO_VALUES!r}")
