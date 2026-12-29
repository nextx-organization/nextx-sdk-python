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
  from ..models.contact_returning_order_dto import ContactReturningOrderDto





T = TypeVar("T", bound="ContactReturningOrdersDto")



@_attrs_define
class ContactReturningOrdersDto:
    

    count: int | Unset = UNSET
    """ Số lượng """
    total: float | Unset = UNSET
    """ Tổng cộng """
    latest_at: datetime.datetime | None | Unset = UNSET
    """ Lần gần nhất """
    items: list[ContactReturningOrderDto] | None | Unset = UNSET
    """ Danh sách các dòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contact_returning_order_dto import ContactReturningOrderDto # noqa: PLC0415
        count = self.count

        total = self.total

        latest_at: None | str | Unset
        if isinstance(self.latest_at, Unset):
            latest_at = UNSET
        elif isinstance(self.latest_at, datetime.datetime):
            latest_at = self.latest_at.isoformat()
        else:
            latest_at = self.latest_at

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if count is not UNSET:
            field_dict["count"] = count
        if total is not UNSET:
            field_dict["total"] = total
        if latest_at is not UNSET:
            field_dict["latestAt"] = latest_at
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contact_returning_order_dto import ContactReturningOrderDto # noqa: PLC0415
        d = dict(src_dict)
        count = d.pop("count", UNSET)

        total = d.pop("total", UNSET)

        def _parse_latest_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                latest_at_type_0 = datetime.datetime.fromisoformat(data)



                return latest_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        latest_at = _parse_latest_at(d.pop("latestAt", UNSET))


        def _parse_items(data: object) -> list[ContactReturningOrderDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = ContactReturningOrderDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContactReturningOrderDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        contact_returning_orders_dto = cls(
            count=count,
            total=total,
            latest_at=latest_at,
            items=items,
        )

        return contact_returning_orders_dto

