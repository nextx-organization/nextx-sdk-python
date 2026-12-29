from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="CreateMemberGoalRequest")



@_attrs_define
class CreateMemberGoalRequest:
    

    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    target_date: datetime.date | Unset = UNSET
    """ Ngày cần đạt mục tiêu """
    target_weight_kg: float | None | Unset = UNSET
    """ Mục tiêu cân nặng, kg """
    target_body_fat_kg: float | None | Unset = UNSET
    """ Mục tiêu khối lượng mỡ, kg """
    target_body_fat_pct: float | None | Unset = UNSET
    """ Mục tiêu tỷ lệ mỡ, % """
    target_muscle_mass_kg: float | None | Unset = UNSET
    """ Mục tiêu khối lượng cơ, kg """
    note: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        target_date: str | Unset = UNSET
        if not isinstance(self.target_date, Unset):
            target_date = self.target_date.isoformat()

        target_weight_kg: float | None | Unset
        if isinstance(self.target_weight_kg, Unset):
            target_weight_kg = UNSET
        else:
            target_weight_kg = self.target_weight_kg

        target_body_fat_kg: float | None | Unset
        if isinstance(self.target_body_fat_kg, Unset):
            target_body_fat_kg = UNSET
        else:
            target_body_fat_kg = self.target_body_fat_kg

        target_body_fat_pct: float | None | Unset
        if isinstance(self.target_body_fat_pct, Unset):
            target_body_fat_pct = UNSET
        else:
            target_body_fat_pct = self.target_body_fat_pct

        target_muscle_mass_kg: float | None | Unset
        if isinstance(self.target_muscle_mass_kg, Unset):
            target_muscle_mass_kg = UNSET
        else:
            target_muscle_mass_kg = self.target_muscle_mass_kg

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if target_date is not UNSET:
            field_dict["targetDate"] = target_date
        if target_weight_kg is not UNSET:
            field_dict["targetWeightKg"] = target_weight_kg
        if target_body_fat_kg is not UNSET:
            field_dict["targetBodyFatKg"] = target_body_fat_kg
        if target_body_fat_pct is not UNSET:
            field_dict["targetBodyFatPct"] = target_body_fat_pct
        if target_muscle_mass_kg is not UNSET:
            field_dict["targetMuscleMassKg"] = target_muscle_mass_kg
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)



                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))


        _target_date = d.pop("targetDate", UNSET)
        target_date: datetime.date | Unset
        if isinstance(_target_date,  Unset):
            target_date = UNSET
        else:
            target_date = datetime.date.fromisoformat(_target_date)




        def _parse_target_weight_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        target_weight_kg = _parse_target_weight_kg(d.pop("targetWeightKg", UNSET))


        def _parse_target_body_fat_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        target_body_fat_kg = _parse_target_body_fat_kg(d.pop("targetBodyFatKg", UNSET))


        def _parse_target_body_fat_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        target_body_fat_pct = _parse_target_body_fat_pct(d.pop("targetBodyFatPct", UNSET))


        def _parse_target_muscle_mass_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        target_muscle_mass_kg = _parse_target_muscle_mass_kg(d.pop("targetMuscleMassKg", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        create_member_goal_request = cls(
            start_date=start_date,
            target_date=target_date,
            target_weight_kg=target_weight_kg,
            target_body_fat_kg=target_body_fat_kg,
            target_body_fat_pct=target_body_fat_pct,
            target_muscle_mass_kg=target_muscle_mass_kg,
            note=note,
        )

        return create_member_goal_request

