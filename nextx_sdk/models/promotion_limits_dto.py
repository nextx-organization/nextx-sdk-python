from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.promotion_limits_dto_stacking_mode import check_promotion_limits_dto_stacking_mode
from ..models.promotion_limits_dto_stacking_mode import PromotionLimitsDtoStackingMode
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="PromotionLimitsDto")



@_attrs_define
class PromotionLimitsDto:
    

    valid_to: datetime.date | None | Unset = UNSET
    """ Hiệu lực đến """
    total_usage_limit: int | None | Unset = UNSET
    """ Tổng số lượt tối đa, `null` là không giới hạn """
    per_customer_limit: int | None | Unset = UNSET
    """ Số lượt tối đa mỗi khách, `null` là không giới hạn """
    stacking_mode: PromotionLimitsDtoStackingMode | Unset = UNSET
    """ Dùng cùng khuyến mãi khác: `BestOnly` chỉ lấy mức tốt nhất, `Stack` cộng dồn """
    priority: int | Unset = UNSET
    """ Mức ưu tiên """





    def to_dict(self) -> dict[str, Any]:
        valid_to: None | str | Unset
        if isinstance(self.valid_to, Unset):
            valid_to = UNSET
        elif isinstance(self.valid_to, datetime.date):
            valid_to = self.valid_to.isoformat()
        else:
            valid_to = self.valid_to

        total_usage_limit: int | None | Unset
        if isinstance(self.total_usage_limit, Unset):
            total_usage_limit = UNSET
        else:
            total_usage_limit = self.total_usage_limit

        per_customer_limit: int | None | Unset
        if isinstance(self.per_customer_limit, Unset):
            per_customer_limit = UNSET
        else:
            per_customer_limit = self.per_customer_limit

        stacking_mode: str | Unset = UNSET
        if not isinstance(self.stacking_mode, Unset):
            stacking_mode = self.stacking_mode


        priority = self.priority


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if valid_to is not UNSET:
            field_dict["validTo"] = valid_to
        if total_usage_limit is not UNSET:
            field_dict["totalUsageLimit"] = total_usage_limit
        if per_customer_limit is not UNSET:
            field_dict["perCustomerLimit"] = per_customer_limit
        if stacking_mode is not UNSET:
            field_dict["stackingMode"] = stacking_mode
        if priority is not UNSET:
            field_dict["priority"] = priority

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_valid_to(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_to_type_0 = datetime.date.fromisoformat(data)



                return valid_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        valid_to = _parse_valid_to(d.pop("validTo", UNSET))


        def _parse_total_usage_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_usage_limit = _parse_total_usage_limit(d.pop("totalUsageLimit", UNSET))


        def _parse_per_customer_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        per_customer_limit = _parse_per_customer_limit(d.pop("perCustomerLimit", UNSET))


        _stacking_mode = d.pop("stackingMode", UNSET)
        stacking_mode: PromotionLimitsDtoStackingMode | Unset
        if isinstance(_stacking_mode,  Unset):
            stacking_mode = UNSET
        else:
            stacking_mode = check_promotion_limits_dto_stacking_mode(_stacking_mode)




        priority = d.pop("priority", UNSET)

        promotion_limits_dto = cls(
            valid_to=valid_to,
            total_usage_limit=total_usage_limit,
            per_customer_limit=per_customer_limit,
            stacking_mode=stacking_mode,
            priority=priority,
        )

        return promotion_limits_dto

