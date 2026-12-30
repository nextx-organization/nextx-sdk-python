from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.membership_tier_dto_discount_type import check_membership_tier_dto_discount_type
from ..models.membership_tier_dto_discount_type import MembershipTierDtoDiscountType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="MembershipTierDto")



@_attrs_define
class MembershipTierDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    min_spend: float | Unset = UNSET
    """ Chi tiêu tối thiểu của hạng, VND """
    max_spend: float | None | Unset = UNSET
    """ Chi tiêu tối đa của hạng, VND """
    discount_value: float | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    discount_type: MembershipTierDtoDiscountType | Unset = UNSET
    """ Kiểu giảm: `Percent` theo %, `Fixed` theo số tiền """
    color: None | str | Unset = UNSET
    """ Màu hiển thị """
    display_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    member_count: int | Unset = UNSET
    """ Số người chơi thuộc hạng """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        min_spend = self.min_spend

        max_spend: float | None | Unset
        if isinstance(self.max_spend, Unset):
            max_spend = UNSET
        else:
            max_spend = self.max_spend

        discount_value = self.discount_value

        discount_type: str | Unset = UNSET
        if not isinstance(self.discount_type, Unset):
            discount_type = self.discount_type


        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        display_order = self.display_order

        is_active = self.is_active

        member_count = self.member_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if min_spend is not UNSET:
            field_dict["minSpend"] = min_spend
        if max_spend is not UNSET:
            field_dict["maxSpend"] = max_spend
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if color is not UNSET:
            field_dict["color"] = color
        if display_order is not UNSET:
            field_dict["displayOrder"] = display_order
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if member_count is not UNSET:
            field_dict["memberCount"] = member_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        min_spend = d.pop("minSpend", UNSET)

        def _parse_max_spend(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_spend = _parse_max_spend(d.pop("maxSpend", UNSET))


        discount_value = d.pop("discountValue", UNSET)

        _discount_type = d.pop("discountType", UNSET)
        discount_type: MembershipTierDtoDiscountType | Unset
        if isinstance(_discount_type,  Unset):
            discount_type = UNSET
        else:
            discount_type = check_membership_tier_dto_discount_type(_discount_type)




        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        display_order = d.pop("displayOrder", UNSET)

        is_active = d.pop("isActive", UNSET)

        member_count = d.pop("memberCount", UNSET)

        membership_tier_dto = cls(
            id=id,
            code=code,
            name=name,
            min_spend=min_spend,
            max_spend=max_spend,
            discount_value=discount_value,
            discount_type=discount_type,
            color=color,
            display_order=display_order,
            is_active=is_active,
            member_count=member_count,
        )

        return membership_tier_dto

