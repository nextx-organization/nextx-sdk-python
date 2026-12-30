from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.tracked_entitlement_dto import TrackedEntitlementDto
  from ..models.tracking_page_dto_counts_type_0 import TrackingPageDtoCountsType0





T = TypeVar("T", bound="TrackingPageDto")



@_attrs_define
class TrackingPageDto:
    

    items: list[TrackedEntitlementDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    total: int | Unset = UNSET
    """ Tổng cộng """
    page: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    counts: None | TrackingPageDtoCountsType0 | Unset = UNSET
    """ Số khách theo từng bộ lọc """
    debt_live: bool | Unset = UNSET
    """ `false` khi công nợ là số lưu gần nhất """





    def to_dict(self) -> dict[str, Any]:
        from ..models.tracked_entitlement_dto import TrackedEntitlementDto # noqa: PLC0415
        from ..models.tracking_page_dto_counts_type_0 import TrackingPageDtoCountsType0 # noqa: PLC0415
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

        total = self.total

        page = self.page

        page_size = self.page_size

        counts: dict[str, Any] | None | Unset
        if isinstance(self.counts, Unset):
            counts = UNSET
        elif isinstance(self.counts, TrackingPageDtoCountsType0):
            counts = self.counts.to_dict()
        else:
            counts = self.counts

        debt_live = self.debt_live


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if items is not UNSET:
            field_dict["items"] = items
        if total is not UNSET:
            field_dict["total"] = total
        if page is not UNSET:
            field_dict["page"] = page
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if counts is not UNSET:
            field_dict["counts"] = counts
        if debt_live is not UNSET:
            field_dict["debtLive"] = debt_live

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tracked_entitlement_dto import TrackedEntitlementDto # noqa: PLC0415
        from ..models.tracking_page_dto_counts_type_0 import TrackingPageDtoCountsType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[TrackedEntitlementDto] | None | Unset:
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
                    items_type_0_item = TrackedEntitlementDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TrackedEntitlementDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        total = d.pop("total", UNSET)

        page = d.pop("page", UNSET)

        page_size = d.pop("pageSize", UNSET)

        def _parse_counts(data: object) -> None | TrackingPageDtoCountsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                counts_type_0 = TrackingPageDtoCountsType0.from_dict(data)



                return counts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TrackingPageDtoCountsType0 | Unset, data)

        counts = _parse_counts(d.pop("counts", UNSET))


        debt_live = d.pop("debtLive", UNSET)

        tracking_page_dto = cls(
            items=items,
            total=total,
            page=page,
            page_size=page_size,
            counts=counts,
            debt_live=debt_live,
        )

        return tracking_page_dto

