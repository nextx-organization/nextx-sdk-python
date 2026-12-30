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

if TYPE_CHECKING:
  from ..models.program_step_dto import ProgramStepDto





T = TypeVar("T", bound="ProgramDetailDto")



@_attrs_define
class ProgramDetailDto:
    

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
    steps: list[ProgramStepDto] | None
    """ Các bước """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    description: None | str | Unset = UNSET
    """ Mô tả """





    def to_dict(self) -> dict[str, Any]:
        from ..models.program_step_dto import ProgramStepDto # noqa: PLC0415
        id = str(self.id)

        name: None | str
        name = self.name

        duration_days = self.duration_days

        day_zero_mode: None | str
        day_zero_mode = self.day_zero_mode

        alerts_enabled = self.alerts_enabled

        auto_close_grace_days = self.auto_close_grace_days

        is_active = self.is_active

        steps: list[dict[str, Any]] | None
        if isinstance(self.steps, list):
            steps = []
            for steps_type_0_item_data in self.steps:
                steps_type_0_item = steps_type_0_item_data.to_dict()
                steps.append(steps_type_0_item)


        else:
            steps = self.steps

        created_at = self.created_at.isoformat()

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
            "steps": steps,
            "createdAt": created_at,
        })
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.program_step_dto import ProgramStepDto # noqa: PLC0415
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

        def _parse_steps(data: object) -> list[ProgramStepDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                steps_type_0 = []
                _steps_type_0 = data
                for steps_type_0_item_data in (_steps_type_0):
                    steps_type_0_item = ProgramStepDto.from_dict(steps_type_0_item_data)



                    steps_type_0.append(steps_type_0_item)

                return steps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProgramStepDto] | None, data)

        steps = _parse_steps(d.pop("steps"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        program_detail_dto = cls(
            id=id,
            name=name,
            duration_days=duration_days,
            day_zero_mode=day_zero_mode,
            alerts_enabled=alerts_enabled,
            auto_close_grace_days=auto_close_grace_days,
            is_active=is_active,
            steps=steps,
            created_at=created_at,
            description=description,
        )

        return program_detail_dto

