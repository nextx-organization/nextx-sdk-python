from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.order_item_delivery_part import OrderItemDeliveryPart





T = TypeVar("T", bound="OrderItemDeliveryPlan")



@_attrs_define
class OrderItemDeliveryPlan:
    

    requested_date: datetime.date | Unset = UNSET
    """ Ngày khách muốn nhận """
    is_priority: bool | Unset = UNSET
    """ Ưu tiên giao """
    parts: list[OrderItemDeliveryPart] | None | Unset = UNSET
    """ Các phần """





    def to_dict(self) -> dict[str, Any]:
        from ..models.order_item_delivery_part import OrderItemDeliveryPart # noqa: PLC0415
        requested_date: str | Unset = UNSET
        if not isinstance(self.requested_date, Unset):
            requested_date = self.requested_date.isoformat()

        is_priority = self.is_priority

        parts: list[dict[str, Any]] | None | Unset
        if isinstance(self.parts, Unset):
            parts = UNSET
        elif isinstance(self.parts, list):
            parts = []
            for parts_type_0_item_data in self.parts:
                parts_type_0_item = parts_type_0_item_data.to_dict()
                parts.append(parts_type_0_item)


        else:
            parts = self.parts


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if requested_date is not UNSET:
            field_dict["requestedDate"] = requested_date
        if is_priority is not UNSET:
            field_dict["isPriority"] = is_priority
        if parts is not UNSET:
            field_dict["parts"] = parts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.order_item_delivery_part import OrderItemDeliveryPart # noqa: PLC0415
        d = dict(src_dict)
        _requested_date = d.pop("requestedDate", UNSET)
        requested_date: datetime.date | Unset
        if isinstance(_requested_date,  Unset):
            requested_date = UNSET
        else:
            requested_date = datetime.date.fromisoformat(_requested_date)




        is_priority = d.pop("isPriority", UNSET)

        def _parse_parts(data: object) -> list[OrderItemDeliveryPart] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                parts_type_0 = []
                _parts_type_0 = data
                for parts_type_0_item_data in (_parts_type_0):
                    parts_type_0_item = OrderItemDeliveryPart.from_dict(parts_type_0_item_data)



                    parts_type_0.append(parts_type_0_item)

                return parts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OrderItemDeliveryPart] | None | Unset, data)

        parts = _parse_parts(d.pop("parts", UNSET))


        order_item_delivery_plan = cls(
            requested_date=requested_date,
            is_priority=is_priority,
            parts=parts,
        )

        return order_item_delivery_plan

