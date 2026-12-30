from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.paid_not_invoiced_item_dto import PaidNotInvoicedItemDto





T = TypeVar("T", bound="PaidNotInvoicedPageDto")



@_attrs_define
class PaidNotInvoicedPageDto:
    

    total_count: int | Unset = UNSET
    """ Tổng số bản ghi khớp bộ lọc """
    total_amount: float | Unset = UNSET
    """ Tổng tiền, VND """
    page_number: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    items: list[PaidNotInvoicedItemDto] | None | Unset = UNSET
    """ Danh sách các dòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.paid_not_invoiced_item_dto import PaidNotInvoicedItemDto # noqa: PLC0415
        total_count = self.total_count

        total_amount = self.total_amount

        page_number = self.page_number

        page_size = self.page_size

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
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if page_number is not UNSET:
            field_dict["pageNumber"] = page_number
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.paid_not_invoiced_item_dto import PaidNotInvoicedItemDto # noqa: PLC0415
        d = dict(src_dict)
        total_count = d.pop("totalCount", UNSET)

        total_amount = d.pop("totalAmount", UNSET)

        page_number = d.pop("pageNumber", UNSET)

        page_size = d.pop("pageSize", UNSET)

        def _parse_items(data: object) -> list[PaidNotInvoicedItemDto] | None | Unset:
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
                    items_type_0_item = PaidNotInvoicedItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PaidNotInvoicedItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        paid_not_invoiced_page_dto = cls(
            total_count=total_count,
            total_amount=total_amount,
            page_number=page_number,
            page_size=page_size,
            items=items,
        )

        return paid_not_invoiced_page_dto

