from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.open_api_inventory_item_dto import OpenApiInventoryItemDto





T = TypeVar("T", bound="OpenApiInventoryListDto")



@_attrs_define
class OpenApiInventoryListDto:
    

    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    page: int | Unset = UNSET
    """ Trang cần lấy, bắt đầu từ 1 """
    page_size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    total_count: int | Unset = UNSET
    """ Tổng số bản ghi khớp bộ lọc """
    items: list[OpenApiInventoryItemDto] | None | Unset = UNSET
    """ Các dòng hàng """
    not_found: list[str] | None | Unset = UNSET
    """ Các mã không tìm thấy """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_inventory_item_dto import OpenApiInventoryItemDto # noqa: PLC0415
        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        page = self.page

        page_size = self.page_size

        total_count = self.total_count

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

        not_found: list[str] | None | Unset
        if isinstance(self.not_found, Unset):
            not_found = UNSET
        elif isinstance(self.not_found, list):
            not_found = self.not_found


        else:
            not_found = self.not_found


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if page is not UNSET:
            field_dict["page"] = page
        if page_size is not UNSET:
            field_dict["pageSize"] = page_size
        if total_count is not UNSET:
            field_dict["totalCount"] = total_count
        if items is not UNSET:
            field_dict["items"] = items
        if not_found is not UNSET:
            field_dict["notFound"] = not_found

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_inventory_item_dto import OpenApiInventoryItemDto # noqa: PLC0415
        d = dict(src_dict)
        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        page = d.pop("page", UNSET)

        page_size = d.pop("pageSize", UNSET)

        total_count = d.pop("totalCount", UNSET)

        def _parse_items(data: object) -> list[OpenApiInventoryItemDto] | None | Unset:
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
                    items_type_0_item = OpenApiInventoryItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiInventoryItemDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        def _parse_not_found(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                not_found_type_0 = cast(list[str], data)

                return not_found_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        not_found = _parse_not_found(d.pop("notFound", UNSET))


        open_api_inventory_list_dto = cls(
            branch_id=branch_id,
            page=page,
            page_size=page_size,
            total_count=total_count,
            items=items,
            not_found=not_found,
        )

        return open_api_inventory_list_dto

