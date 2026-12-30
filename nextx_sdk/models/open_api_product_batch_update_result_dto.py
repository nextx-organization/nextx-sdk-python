from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.open_api_sync_item_result_dto import OpenApiSyncItemResultDto





T = TypeVar("T", bound="OpenApiProductBatchUpdateResultDto")



@_attrs_define
class OpenApiProductBatchUpdateResultDto:
    

    updated: int | Unset = UNSET
    """ Số đã cập nhật """
    unchanged: int | Unset = UNSET
    """ Số không đổi """
    errors: int | Unset = UNSET
    """ Các lỗi """
    items: list[OpenApiSyncItemResultDto] | None | Unset = UNSET
    """ Các dòng hàng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_sync_item_result_dto import OpenApiSyncItemResultDto # noqa: PLC0415
        updated = self.updated

        unchanged = self.unchanged

        errors = self.errors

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
        if updated is not UNSET:
            field_dict["updated"] = updated
        if unchanged is not UNSET:
            field_dict["unchanged"] = unchanged
        if errors is not UNSET:
            field_dict["errors"] = errors
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_sync_item_result_dto import OpenApiSyncItemResultDto # noqa: PLC0415
        d = dict(src_dict)
        updated = d.pop("updated", UNSET)

        unchanged = d.pop("unchanged", UNSET)

        errors = d.pop("errors", UNSET)

        def _parse_items(data: object) -> list[OpenApiSyncItemResultDto] | None | Unset:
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
                    items_type_0_item = OpenApiSyncItemResultDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiSyncItemResultDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        open_api_product_batch_update_result_dto = cls(
            updated=updated,
            unchanged=unchanged,
            errors=errors,
            items=items,
        )

        return open_api_product_batch_update_result_dto

