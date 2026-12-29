from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.payment_subscription_dto import PaymentSubscriptionDto





T = TypeVar("T", bound="PagedSubscriptionsResult")



@_attrs_define
class PagedSubscriptionsResult:
    

    items: list[PaymentSubscriptionDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    page_number: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    total_pages: int | Unset = UNSET
    """ Tổng số trang """
    total_count: int | Unset = UNSET
    """ Tổng số bản ghi khớp bộ lọc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.payment_subscription_dto import PaymentSubscriptionDto # noqa: PLC0415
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

        page_number = self.page_number

        page_size = self.page_size

        total_pages = self.total_pages

        total_count = self.total_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if items is not UNSET:
            field_dict["items"] = items
        if page_number is not UNSET:
            field_dict["pageNumber"] = page_number
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if total_pages is not UNSET:
            field_dict["totalPages"] = total_pages
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.payment_subscription_dto import PaymentSubscriptionDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[PaymentSubscriptionDto] | None | Unset:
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
                    items_type_0_item = PaymentSubscriptionDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PaymentSubscriptionDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        page_number = d.pop("pageNumber", UNSET)

        page_size = d.pop("pageSize", UNSET)

        total_pages = d.pop("totalPages", UNSET)

        total_count = d.pop("totalCount", UNSET)

        paged_subscriptions_result = cls(
            items=items,
            page_number=page_number,
            page_size=page_size,
            total_pages=total_pages,
            total_count=total_count,
        )

        return paged_subscriptions_result

