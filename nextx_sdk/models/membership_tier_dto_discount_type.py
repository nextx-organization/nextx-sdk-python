from typing import Literal

MembershipTierDtoDiscountType = Literal['Fixed', 'Percent']

MEMBERSHIP_TIER_DTO_DISCOUNT_TYPE_VALUES: set[MembershipTierDtoDiscountType] = { 'Fixed', 'Percent',  }

def check_membership_tier_dto_discount_type(value: str) -> MembershipTierDtoDiscountType:
    if value in MEMBERSHIP_TIER_DTO_DISCOUNT_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MEMBERSHIP_TIER_DTO_DISCOUNT_TYPE_VALUES!r}")
