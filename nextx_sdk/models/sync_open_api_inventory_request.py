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
  from ..models.open_api_stock_request_item import OpenApiStockRequestItem





T = TypeVar("T", bound="SyncOpenApiInventoryRequest")



@_attrs_define
class SyncOpenApiInventoryRequest:
    

    items: list[OpenApiStockRequestItem] | None
    """ Các dòng hàng """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    note: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_stock_request_item import OpenApiStockRequestItem # noqa: PLC0415
        items: list[dict[str, Any]] | None
        if isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "items": items,
        })
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_stock_request_item import OpenApiStockRequestItem # noqa: PLC0415
        d = dict(src_dict)
        def _parse_items(data: object) -> list[OpenApiStockRequestItem] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = OpenApiStockRequestItem.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiStockRequestItem] | None, data)

        items = _parse_items(d.pop("items"))


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        sync_open_api_inventory_request = cls(
            items=items,
            branch_id=branch_id,
            note=note,
        )

        return sync_open_api_inventory_request

