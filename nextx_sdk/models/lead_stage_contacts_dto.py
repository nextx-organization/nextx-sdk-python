from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.lead_stage_contact_dto import LeadStageContactDto





T = TypeVar("T", bound="LeadStageContactsDto")



@_attrs_define
class LeadStageContactsDto:
    

    items: list[LeadStageContactDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    total_count: int | Unset = UNSET
    """ Tổng số bản ghi khớp bộ lọc """
    page: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """





    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_stage_contact_dto import LeadStageContactDto # noqa: PLC0415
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

        total_count = self.total_count

        page = self.page

        page_size = self.page_size


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if items is not UNSET:
            field_dict["items"] = items
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count
        if page is not UNSET:
            field_dict["page"] = page
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_stage_contact_dto import LeadStageContactDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[LeadStageContactDto] | None | Unset:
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
                    items_type_0_item = LeadStageContactDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadStageContactDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        total_count = d.pop("totalCount", UNSET)

        page = d.pop("page", UNSET)

        page_size = d.pop("pageSize", UNSET)

        lead_stage_contacts_dto = cls(
            items=items,
            total_count=total_count,
            page=page,
            page_size=page_size,
        )

        return lead_stage_contacts_dto

