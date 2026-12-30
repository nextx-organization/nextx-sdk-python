from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CleanerRowDto")



@_attrs_define
class CleanerRowDto:
    

    user_id: UUID | Unset = UNSET
    """ Id nhân viên """
    cleaned: int | Unset = UNSET
    """ Số lượt đã dọn """
    avg_minutes: int | None | Unset = UNSET
    """ Thời gian dọn trung bình, phút """
    redo: int | Unset = UNSET
    """ Số lượt phải dọn lại """
    missing: int | Unset = UNSET
    """ Số món thiếu đã báo """





    def to_dict(self) -> dict[str, Any]:
        user_id: str | Unset = UNSET
        if not isinstance(self.user_id, Unset):
            user_id = str(self.user_id)

        cleaned = self.cleaned

        avg_minutes: int | None | Unset
        if isinstance(self.avg_minutes, Unset):
            avg_minutes = UNSET
        else:
            avg_minutes = self.avg_minutes

        redo = self.redo

        missing = self.missing


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if user_id is not UNSET:
            field_dict["userId"] = user_id
        if cleaned is not UNSET:
            field_dict["cleaned"] = cleaned
        if avg_minutes is not UNSET:
            field_dict["avgMinutes"] = avg_minutes
        if redo is not UNSET:
            field_dict["redo"] = redo
        if missing is not UNSET:
            field_dict["missing"] = missing

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _user_id = d.pop("userId", UNSET)
        user_id: UUID | Unset
        if isinstance(_user_id,  Unset):
            user_id = UNSET
        else:
            user_id = UUID(_user_id)




        cleaned = d.pop("cleaned", UNSET)

        def _parse_avg_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        avg_minutes = _parse_avg_minutes(d.pop("avgMinutes", UNSET))


        redo = d.pop("redo", UNSET)

        missing = d.pop("missing", UNSET)

        cleaner_row_dto = cls(
            user_id=user_id,
            cleaned=cleaned,
            avg_minutes=avg_minutes,
            redo=redo,
            missing=missing,
        )

        return cleaner_row_dto

