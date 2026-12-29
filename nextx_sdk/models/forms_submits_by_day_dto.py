from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="FormsSubmitsByDayDto")



@_attrs_define
class FormsSubmitsByDayDto:
    

    date: None | str | Unset = UNSET
    """ Ngày """
    submits: int | Unset = UNSET
    """ Số lượt gửi """





    def to_dict(self) -> dict[str, Any]:
        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        else:
            date = self.date

        submits = self.submits


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if submits is not UNSET:
            field_dict["submits"] = submits

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_date(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        date = _parse_date(d.pop("date", UNSET))


        submits = d.pop("submits", UNSET)

        forms_submits_by_day_dto = cls(
            date=date,
            submits=submits,
        )

        return forms_submits_by_day_dto

