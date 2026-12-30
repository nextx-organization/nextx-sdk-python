from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from uuid import UUID






T = TypeVar("T", bound="PipelineStaffRowDto")



@_attrs_define
class PipelineStaffRowDto:
    

    staff_id: UUID | Unset = UNSET
    """ Id nhân viên """
    open_: int | Unset = UNSET
    """ Số đang mở """
    live_value: float | Unset = UNSET
    """ Giá trị cơ hội có hoạt động trong 30 ngày qua, VND """
    stalled: int | Unset = UNSET
    """ Số cơ hội đã 15 đến 30 ngày không có hoạt động """
    dead: int | Unset = UNSET
    """ Số cơ hội hơn 30 ngày không có hoạt động """





    def to_dict(self) -> dict[str, Any]:
        staff_id: str | Unset = UNSET
        if not isinstance(self.staff_id, Unset):
            staff_id = str(self.staff_id)

        open_ = self.open_

        live_value = self.live_value

        stalled = self.stalled

        dead = self.dead


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if staff_id is not UNSET:
            field_dict["staffId"] = staff_id
        if open_ is not UNSET:
            field_dict["open"] = open_
        if live_value is not UNSET:
            field_dict["liveValue"] = live_value
        if stalled is not UNSET:
            field_dict["stalled"] = stalled
        if dead is not UNSET:
            field_dict["dead"] = dead

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _staff_id = d.pop("staffId", UNSET)
        staff_id: UUID | Unset
        if isinstance(_staff_id,  Unset):
            staff_id = UNSET
        else:
            staff_id = UUID(_staff_id)




        open_ = d.pop("open", UNSET)

        live_value = d.pop("liveValue", UNSET)

        stalled = d.pop("stalled", UNSET)

        dead = d.pop("dead", UNSET)

        pipeline_staff_row_dto = cls(
            staff_id=staff_id,
            open_=open_,
            live_value=live_value,
            stalled=stalled,
            dead=dead,
        )

        return pipeline_staff_row_dto

