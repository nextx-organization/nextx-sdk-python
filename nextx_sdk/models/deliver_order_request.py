from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="DeliverOrderRequest")



@_attrs_define
class DeliverOrderRequest:
    

    delivery_employee_id: UUID
    """ Id nhân viên giao hàng """
    scheduled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hẹn """





    def to_dict(self) -> dict[str, Any]:
        delivery_employee_id = str(self.delivery_employee_id)

        scheduled_at: None | str | Unset
        if isinstance(self.scheduled_at, Unset):
            scheduled_at = UNSET
        elif isinstance(self.scheduled_at, datetime.datetime):
            scheduled_at = self.scheduled_at.isoformat()
        else:
            scheduled_at = self.scheduled_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "deliveryEmployeeId": delivery_employee_id,
        })
        if scheduled_at is not UNSET:
            field_dict["scheduledAt"] = scheduled_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delivery_employee_id = UUID(d.pop("deliveryEmployeeId"))




        def _parse_scheduled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_at_type_0 = datetime.datetime.fromisoformat(data)



                return scheduled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        scheduled_at = _parse_scheduled_at(d.pop("scheduledAt", UNSET))


        deliver_order_request = cls(
            delivery_employee_id=delivery_employee_id,
            scheduled_at=scheduled_at,
        )

        return deliver_order_request

