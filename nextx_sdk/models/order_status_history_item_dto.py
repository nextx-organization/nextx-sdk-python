from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="OrderStatusHistoryItemDto")



@_attrs_define
class OrderStatusHistoryItemDto:
    

    old_status: None | str | Unset = UNSET
    """ Trạng thái cũ """
    new_status: None | str | Unset = UNSET
    """ Trạng thái mới """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    changed_by: None | Unset | UUID = UNSET
    """ Id người đổi """
    changed_by_name: None | str | Unset = UNSET
    """ Người đổi """
    changed_at: datetime.datetime | Unset = UNSET
    """ Thời điểm đổi """





    def to_dict(self) -> dict[str, Any]:
        old_status: None | str | Unset
        if isinstance(self.old_status, Unset):
            old_status = UNSET
        else:
            old_status = self.old_status

        new_status: None | str | Unset
        if isinstance(self.new_status, Unset):
            new_status = UNSET
        else:
            new_status = self.new_status

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        changed_by: None | str | Unset
        if isinstance(self.changed_by, Unset):
            changed_by = UNSET
        elif isinstance(self.changed_by, UUID):
            changed_by = str(self.changed_by)
        else:
            changed_by = self.changed_by

        changed_by_name: None | str | Unset
        if isinstance(self.changed_by_name, Unset):
            changed_by_name = UNSET
        else:
            changed_by_name = self.changed_by_name

        changed_at: str | Unset = UNSET
        if not isinstance(self.changed_at, Unset):
            changed_at = self.changed_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if old_status is not UNSET:
            field_dict["oldStatus"] = old_status
        if new_status is not UNSET:
            field_dict["newStatus"] = new_status
        if note is not UNSET:
            field_dict["note"] = note
        if changed_by is not UNSET:
            field_dict["changedBy"] = changed_by
        if changed_by_name is not UNSET:
            field_dict["changedByName"] = changed_by_name
        if changed_at is not UNSET:
            field_dict["changedAt"] = changed_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_old_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        old_status = _parse_old_status(d.pop("oldStatus", UNSET))


        def _parse_new_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        new_status = _parse_new_status(d.pop("newStatus", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_changed_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                changed_by_type_0 = UUID(data)



                return changed_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        changed_by = _parse_changed_by(d.pop("changedBy", UNSET))


        def _parse_changed_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        changed_by_name = _parse_changed_by_name(d.pop("changedByName", UNSET))


        _changed_at = d.pop("changedAt", UNSET)
        changed_at: datetime.datetime | Unset
        if isinstance(_changed_at,  Unset):
            changed_at = UNSET
        else:
            changed_at = datetime.datetime.fromisoformat(_changed_at)




        order_status_history_item_dto = cls(
            old_status=old_status,
            new_status=new_status,
            note=note,
            changed_by=changed_by,
            changed_by_name=changed_by_name,
            changed_at=changed_at,
        )

        return order_status_history_item_dto

