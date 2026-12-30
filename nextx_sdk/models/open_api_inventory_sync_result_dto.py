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
  from ..models.open_api_sync_item_result_dto import OpenApiSyncItemResultDto





T = TypeVar("T", bound="OpenApiInventorySyncResultDto")



@_attrs_define
class OpenApiInventorySyncResultDto:
    

    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    document_code: None | str | Unset = UNSET
    """ Mã phiếu """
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
        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        document_code: None | str | Unset
        if isinstance(self.document_code, Unset):
            document_code = UNSET
        else:
            document_code = self.document_code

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
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if document_code is not UNSET:
            field_dict["documentCode"] = document_code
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
        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_document_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        document_code = _parse_document_code(d.pop("documentCode", UNSET))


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


        open_api_inventory_sync_result_dto = cls(
            branch_id=branch_id,
            document_code=document_code,
            updated=updated,
            unchanged=unchanged,
            errors=errors,
            items=items,
        )

        return open_api_inventory_sync_result_dto

