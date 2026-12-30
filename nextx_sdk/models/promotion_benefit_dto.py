from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.promotion_benefit_dto_applies_to import check_promotion_benefit_dto_applies_to
from ..models.promotion_benefit_dto_applies_to import PromotionBenefitDtoAppliesTo
from ..models.promotion_benefit_dto_benefit_type import check_promotion_benefit_dto_benefit_type
from ..models.promotion_benefit_dto_benefit_type import PromotionBenefitDtoBenefitType
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PromotionBenefitDto")



@_attrs_define
class PromotionBenefitDto:
    

    benefit_type: PromotionBenefitDtoBenefitType | Unset = UNSET
    """ Loại ưu đãi: `Percent` theo %, `Amount` theo số tiền, `BonusHours` tặng giờ, `FixedPrice` đồng giá """
    benefit_value: float | Unset = UNSET
    """ Mức ưu đãi, hiểu theo `benefitType` """
    max_discount_amount: float | None | Unset = UNSET
    """ Giảm tối đa, VND """
    applies_to: PromotionBenefitDtoAppliesTo | Unset = UNSET
    """ Phần được giảm: `CourtOnly` chỉ tiền sân, `WholeOrder` cả đơn """
    min_order_amount: float | Unset = UNSET
    """ Đơn tối thiểu, VND """
    min_hours: float | Unset = UNSET
    """ Số giờ chơi tối thiểu """





    def to_dict(self) -> dict[str, Any]:
        benefit_type: str | Unset = UNSET
        if not isinstance(self.benefit_type, Unset):
            benefit_type = self.benefit_type


        benefit_value = self.benefit_value

        max_discount_amount: float | None | Unset
        if isinstance(self.max_discount_amount, Unset):
            max_discount_amount = UNSET
        else:
            max_discount_amount = self.max_discount_amount

        applies_to: str | Unset = UNSET
        if not isinstance(self.applies_to, Unset):
            applies_to = self.applies_to


        min_order_amount = self.min_order_amount

        min_hours = self.min_hours


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if benefit_type is not UNSET:
            field_dict["benefitType"] = benefit_type
        if benefit_value is not UNSET:
            field_dict["benefitValue"] = benefit_value
        if max_discount_amount is not UNSET:
            field_dict["maxDiscountAmount"] = max_discount_amount
        if applies_to is not UNSET:
            field_dict["appliesTo"] = applies_to
        if min_order_amount is not UNSET:
            field_dict["minOrderAmount"] = min_order_amount
        if min_hours is not UNSET:
            field_dict["minHours"] = min_hours

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _benefit_type = d.pop("benefitType", UNSET)
        benefit_type: PromotionBenefitDtoBenefitType | Unset
        if isinstance(_benefit_type,  Unset):
            benefit_type = UNSET
        else:
            benefit_type = check_promotion_benefit_dto_benefit_type(_benefit_type)




        benefit_value = d.pop("benefitValue", UNSET)

        def _parse_max_discount_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_discount_amount = _parse_max_discount_amount(d.pop("maxDiscountAmount", UNSET))


        _applies_to = d.pop("appliesTo", UNSET)
        applies_to: PromotionBenefitDtoAppliesTo | Unset
        if isinstance(_applies_to,  Unset):
            applies_to = UNSET
        else:
            applies_to = check_promotion_benefit_dto_applies_to(_applies_to)




        min_order_amount = d.pop("minOrderAmount", UNSET)

        min_hours = d.pop("minHours", UNSET)

        promotion_benefit_dto = cls(
            benefit_type=benefit_type,
            benefit_value=benefit_value,
            max_discount_amount=max_discount_amount,
            applies_to=applies_to,
            min_order_amount=min_order_amount,
            min_hours=min_hours,
        )

        return promotion_benefit_dto

