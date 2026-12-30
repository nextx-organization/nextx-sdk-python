from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.clock_record_input_type import check_clock_record_input_type
from ..models.clock_record_input_type import ClockRecordInputType
from typing import cast
import datetime






T = TypeVar("T", bound="ClockRecordInput")



@_attrs_define
class ClockRecordInput:
    

    clocked_at: datetime.datetime
    """ Thời điểm chấm công """
    type_: ClockRecordInputType
    """ Loại """





    def to_dict(self) -> dict[str, Any]:
        clocked_at = self.clocked_at.isoformat()

        type_: str = self.type_


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "clockedAt": clocked_at,
            "type": type_,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        clocked_at = datetime.datetime.fromisoformat(d.pop("clockedAt"))




        type_ = check_clock_record_input_type(d.pop("type"))




        clock_record_input = cls(
            clocked_at=clocked_at,
            type_=type_,
        )

        return clock_record_input

