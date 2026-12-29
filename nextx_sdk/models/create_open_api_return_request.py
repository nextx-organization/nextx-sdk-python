from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.open_api_return_item_request import OpenApiReturnItemRequest





T = TypeVar("T", bound="CreateOpenApiReturnRequest")



@_attrs_define
class CreateOpenApiReturnRequest:
    

    external_return_id: None | str
    """ Mã phiếu trả bên hệ thống của bạn; dùng để tránh tạo trùng """
    reason: None | str
    """ Lý do """
    items: list[OpenApiReturnItemRequest] | None | Unset = UNSET
    """ Các dòng hàng """
    note: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        from ..models.open_api_return_item_request import OpenApiReturnItemRequest # noqa: PLC0415
        external_return_id: None | str
        external_return_id = self.external_return_id

        reason: None | str
        reason = self.reason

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

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "externalReturnId": external_return_id,
            "reason": reason,
        })
        if items is not UNSET:
            field_dict["items"] = items
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.open_api_return_item_request import OpenApiReturnItemRequest # noqa: PLC0415
        d = dict(src_dict)
        def _parse_external_return_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_return_id = _parse_external_return_id(d.pop("externalReturnId"))


        def _parse_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        reason = _parse_reason(d.pop("reason"))


        def _parse_items(data: object) -> list[OpenApiReturnItemRequest] | None | Unset:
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
                    items_type_0_item = OpenApiReturnItemRequest.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OpenApiReturnItemRequest] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        create_open_api_return_request = cls(
            external_return_id=external_return_id,
            reason=reason,
            items=items,
            note=note,
        )

        return create_open_api_return_request

