from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.care_list_dto_counts_type_0 import CareListDtoCountsType0
  from ..models.care_row_dto import CareRowDto





T = TypeVar("T", bound="CareListDto")



@_attrs_define
class CareListDto:
    

    items: list[CareRowDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    total: int | Unset = UNSET
    """ Tổng cộng """
    page: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    counts: CareListDtoCountsType0 | None | Unset = UNSET
    """ Số khách theo từng bộ lọc """
    contacts_live: bool | Unset = UNSET
    """ `false` khi chưa lấy được thông tin liên hệ từ CRM """





    def to_dict(self) -> dict[str, Any]:
        from ..models.care_list_dto_counts_type_0 import CareListDtoCountsType0 # noqa: PLC0415
        from ..models.care_row_dto import CareRowDto # noqa: PLC0415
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
        elif isinstance(self.counts, CareListDtoCountsType0):
            counts = self.counts.to_dict()
        else:
            counts = self.counts

        contacts_live = self.contacts_live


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
        if contacts_live is not UNSET:
            field_dict["contactsLive"] = contacts_live

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.care_list_dto_counts_type_0 import CareListDtoCountsType0 # noqa: PLC0415
        from ..models.care_row_dto import CareRowDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[CareRowDto] | None | Unset:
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
                    items_type_0_item = CareRowDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CareRowDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        total = d.pop("total", UNSET)

        page = d.pop("page", UNSET)

        page_size = d.pop("pageSize", UNSET)

        def _parse_counts(data: object) -> CareListDtoCountsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                counts_type_0 = CareListDtoCountsType0.from_dict(data)



                return counts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CareListDtoCountsType0 | None | Unset, data)

        counts = _parse_counts(d.pop("counts", UNSET))


        contacts_live = d.pop("contactsLive", UNSET)

        care_list_dto = cls(
            items=items,
            total=total,
            page=page,
            page_size=page_size,
            counts=counts,
            contacts_live=contacts_live,
        )

        return care_list_dto

