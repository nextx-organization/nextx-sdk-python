from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ClockRecordDto")



@_attrs_define
class ClockRecordDto:
    

    clocked_at: datetime.datetime | Unset = UNSET
    """ Thời điểm chấm công """
    type_: None | str | Unset = UNSET
    """ Loại """
    source: None | str | Unset = UNSET
    """ Nguồn """





    def to_dict(self) -> dict[str, Any]:
        clocked_at: str | Unset = UNSET
        if not isinstance(self.clocked_at, Unset):
            clocked_at = self.clocked_at.isoformat()

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if clocked_at is not UNSET:
            field_dict["clockedAt"] = clocked_at
        if type_ is not UNSET:
            field_dict["type"] = type_
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _clocked_at = d.pop("clockedAt", UNSET)
        clocked_at: datetime.datetime | Unset
        if isinstance(_clocked_at,  Unset):
            clocked_at = UNSET
        else:
            clocked_at = datetime.datetime.fromisoformat(_clocked_at)




        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))


        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        clock_record_dto = cls(
            clocked_at=clocked_at,
            type_=type_,
            source=source,
        )

        return clock_record_dto

