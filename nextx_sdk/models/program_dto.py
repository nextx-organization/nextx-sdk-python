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






T = TypeVar("T", bound="ProgramDto")



@_attrs_define
class ProgramDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    duration_days: int
    """ Thời hạn, ngày """
    day_zero_mode: None | str
    alerts_enabled: bool
    auto_close_grace_days: int
    is_active: bool
    """ Đang dùng """
    step_count: int
    """ Số bước """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    anchor_step_count: int
    description: None | str | Unset = UNSET
    """ Mô tả """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name: None | str
        name = self.name

        duration_days = self.duration_days

        day_zero_mode: None | str
        day_zero_mode = self.day_zero_mode

        alerts_enabled = self.alerts_enabled

        auto_close_grace_days = self.auto_close_grace_days

        is_active = self.is_active

        step_count = self.step_count

        created_at = self.created_at.isoformat()

        anchor_step_count = self.anchor_step_count

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "durationDays": duration_days,
            "dayZeroMode": day_zero_mode,
            "alertsEnabled": alerts_enabled,
            "autoCloseGraceDays": auto_close_grace_days,
            "isActive": is_active,
            "stepCount": step_count,
            "createdAt": created_at,
            "anchorStepCount": anchor_step_count,
        })
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        duration_days = d.pop("durationDays")

        def _parse_day_zero_mode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        day_zero_mode = _parse_day_zero_mode(d.pop("dayZeroMode"))


        alerts_enabled = d.pop("alertsEnabled")

        auto_close_grace_days = d.pop("autoCloseGraceDays")

        is_active = d.pop("isActive")

        step_count = d.pop("stepCount")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        anchor_step_count = d.pop("anchorStepCount")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        program_dto = cls(
            id=id,
            name=name,
            duration_days=duration_days,
            day_zero_mode=day_zero_mode,
            alerts_enabled=alerts_enabled,
            auto_close_grace_days=auto_close_grace_days,
            is_active=is_active,
            step_count=step_count,
            created_at=created_at,
            anchor_step_count=anchor_step_count,
            description=description,
        )

        return program_dto

