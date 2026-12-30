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






T = TypeVar("T", bound="StatusHistoryDto")



@_attrs_define
class StatusHistoryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    old_status: None | str | Unset = UNSET
    """ Trạng thái cũ """
    new_status: None | str | Unset = UNSET
    """ Trạng thái mới """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    changed_by: UUID | Unset = UNSET
    """ Id người đổi """
    changed_at: datetime.datetime | Unset = UNSET
    """ Thời điểm đổi """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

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

        changed_by: str | Unset = UNSET
        if not isinstance(self.changed_by, Unset):
            changed_by = str(self.changed_by)

        changed_at: str | Unset = UNSET
        if not isinstance(self.changed_at, Unset):
            changed_at = self.changed_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if old_status is not UNSET:
            field_dict["oldStatus"] = old_status
        if new_status is not UNSET:
            field_dict["newStatus"] = new_status
        if note is not UNSET:
            field_dict["note"] = note
        if changed_by is not UNSET:
            field_dict["changedBy"] = changed_by
        if changed_at is not UNSET:
            field_dict["changedAt"] = changed_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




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


        _changed_by = d.pop("changedBy", UNSET)
        changed_by: UUID | Unset
        if isinstance(_changed_by,  Unset):
            changed_by = UNSET
        else:
            changed_by = UUID(_changed_by)




        _changed_at = d.pop("changedAt", UNSET)
        changed_at: datetime.datetime | Unset
        if isinstance(_changed_at,  Unset):
            changed_at = UNSET
        else:
            changed_at = datetime.datetime.fromisoformat(_changed_at)




        status_history_dto = cls(
            id=id,
            old_status=old_status,
            new_status=new_status,
            note=note,
            changed_by=changed_by,
            changed_at=changed_at,
        )

        return status_history_dto

