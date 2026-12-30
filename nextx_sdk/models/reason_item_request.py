from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.reason_item_request_downtime import check_reason_item_request_downtime
from ..models.reason_item_request_downtime import ReasonItemRequestDowntime
from ..models.reason_item_request_kind import check_reason_item_request_kind
from ..models.reason_item_request_kind import ReasonItemRequestKind
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ReasonItemRequest")



@_attrs_define
class ReasonItemRequest:
    

    name: None | str
    """ Tên """
    kind: ReasonItemRequestKind | Unset = UNSET
    """ Loại """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    is_active: bool | None | Unset = UNSET
    """ Đang dùng """
    downtime: ReasonItemRequestDowntime | Unset = UNSET
    """ Loại dừng máy: `BREAKDOWN` hỏng, `PLANNED` có kế hoạch, `OTHER` khác """





    def to_dict(self) -> dict[str, Any]:
        name: None | str
        name = self.name

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        sort_order = self.sort_order

        is_active: bool | None | Unset
        if isinstance(self.is_active, Unset):
            is_active = UNSET
        else:
            is_active = self.is_active

        downtime: str | Unset = UNSET
        if not isinstance(self.downtime, Unset):
            downtime = self.downtime



        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
        })
        if kind is not UNSET:
            field_dict["kind"] = kind
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if downtime is not UNSET:
            field_dict["downtime"] = downtime

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        _kind = d.pop("kind", UNSET)
        kind: ReasonItemRequestKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_reason_item_request_kind(_kind)




        sort_order = d.pop("sortOrder", UNSET)

        def _parse_is_active(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        is_active = _parse_is_active(d.pop("isActive", UNSET))


        _downtime = d.pop("downtime", UNSET)
        downtime: ReasonItemRequestDowntime | Unset
        if isinstance(_downtime,  Unset):
            downtime = UNSET
        else:
            downtime = check_reason_item_request_downtime(_downtime)




        reason_item_request = cls(
            name=name,
            kind=kind,
            sort_order=sort_order,
            is_active=is_active,
            downtime=downtime,
        )

        return reason_item_request

