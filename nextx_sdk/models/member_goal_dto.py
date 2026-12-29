from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.member_goal_dto_source import check_member_goal_dto_source
from ..models.member_goal_dto_source import MemberGoalDtoSource
from ..models.member_goal_dto_status import check_member_goal_dto_status
from ..models.member_goal_dto_status import MemberGoalDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.goal_progress_dto import GoalProgressDto





T = TypeVar("T", bound="MemberGoalDto")



@_attrs_define
class MemberGoalDto:
    

    id: UUID
    """ Id bản ghi """
    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    branch_id: UUID
    """ Id chi nhánh """
    source: MemberGoalDtoSource
    """ Nguồn """
    status: MemberGoalDtoStatus
    """ Trạng thái """
    start_date: datetime.date
    """ Ngày bắt đầu """
    target_date: datetime.date
    """ Ngày cần đạt mục tiêu """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    enrollment_id: None | Unset | UUID = UNSET
    """ Id lượt tham gia """
    target_weight_kg: float | None | Unset = UNSET
    """ Mục tiêu cân nặng, kg """
    target_body_fat_kg: float | None | Unset = UNSET
    """ Mục tiêu khối lượng mỡ, kg """
    target_body_fat_pct: float | None | Unset = UNSET
    """ Mục tiêu tỷ lệ mỡ, % """
    target_muscle_mass_kg: float | None | Unset = UNSET
    """ Mục tiêu khối lượng cơ, kg """
    baseline_measurement_id: None | Unset | UUID = UNSET
    """ Id lần đo ban đầu """
    baseline_measured_at: datetime.datetime | None | Unset = UNSET
    """ Đo ban đầu lúc """
    baseline_weight_kg: float | None | Unset = UNSET
    """ Cân nặng ban đầu, kg """
    baseline_body_fat_kg: float | None | Unset = UNSET
    """ Khối lượng mỡ ban đầu, kg """
    baseline_body_fat_pct: float | None | Unset = UNSET
    """ Tỷ lệ mỡ ban đầu, % """
    baseline_muscle_mass_kg: float | None | Unset = UNSET
    """ Khối lượng cơ ban đầu, kg """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    closed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm đóng """
    close_reason: None | str | Unset = UNSET
    """ Lý do đóng """
    progress: GoalProgressDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.goal_progress_dto import GoalProgressDto # noqa: PLC0415
        id = str(self.id)

        gym_profile_id = str(self.gym_profile_id)

        branch_id = str(self.branch_id)

        source: str = self.source

        status: str = self.status

        start_date = self.start_date.isoformat()

        target_date = self.target_date.isoformat()

        created_at = self.created_at.isoformat()

        enrollment_id: None | str | Unset
        if isinstance(self.enrollment_id, Unset):
            enrollment_id = UNSET
        elif isinstance(self.enrollment_id, UUID):
            enrollment_id = str(self.enrollment_id)
        else:
            enrollment_id = self.enrollment_id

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

        baseline_measurement_id: None | str | Unset
        if isinstance(self.baseline_measurement_id, Unset):
            baseline_measurement_id = UNSET
        elif isinstance(self.baseline_measurement_id, UUID):
            baseline_measurement_id = str(self.baseline_measurement_id)
        else:
            baseline_measurement_id = self.baseline_measurement_id

        baseline_measured_at: None | str | Unset
        if isinstance(self.baseline_measured_at, Unset):
            baseline_measured_at = UNSET
        elif isinstance(self.baseline_measured_at, datetime.datetime):
            baseline_measured_at = self.baseline_measured_at.isoformat()
        else:
            baseline_measured_at = self.baseline_measured_at

        baseline_weight_kg: float | None | Unset
        if isinstance(self.baseline_weight_kg, Unset):
            baseline_weight_kg = UNSET
        else:
            baseline_weight_kg = self.baseline_weight_kg

        baseline_body_fat_kg: float | None | Unset
        if isinstance(self.baseline_body_fat_kg, Unset):
            baseline_body_fat_kg = UNSET
        else:
            baseline_body_fat_kg = self.baseline_body_fat_kg

        baseline_body_fat_pct: float | None | Unset
        if isinstance(self.baseline_body_fat_pct, Unset):
            baseline_body_fat_pct = UNSET
        else:
            baseline_body_fat_pct = self.baseline_body_fat_pct

        baseline_muscle_mass_kg: float | None | Unset
        if isinstance(self.baseline_muscle_mass_kg, Unset):
            baseline_muscle_mass_kg = UNSET
        else:
            baseline_muscle_mass_kg = self.baseline_muscle_mass_kg

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        close_reason: None | str | Unset
        if isinstance(self.close_reason, Unset):
            close_reason = UNSET
        else:
            close_reason = self.close_reason

        progress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.progress, Unset):
            progress = self.progress.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "gymProfileId": gym_profile_id,
            "branchId": branch_id,
            "source": source,
            "status": status,
            "startDate": start_date,
            "targetDate": target_date,
            "createdAt": created_at,
        })
        if enrollment_id is not UNSET:
            field_dict["enrollmentId"] = enrollment_id
        if target_weight_kg is not UNSET:
            field_dict["targetWeightKg"] = target_weight_kg
        if target_body_fat_kg is not UNSET:
            field_dict["targetBodyFatKg"] = target_body_fat_kg
        if target_body_fat_pct is not UNSET:
            field_dict["targetBodyFatPct"] = target_body_fat_pct
        if target_muscle_mass_kg is not UNSET:
            field_dict["targetMuscleMassKg"] = target_muscle_mass_kg
        if baseline_measurement_id is not UNSET:
            field_dict["baselineMeasurementId"] = baseline_measurement_id
        if baseline_measured_at is not UNSET:
            field_dict["baselineMeasuredAt"] = baseline_measured_at
        if baseline_weight_kg is not UNSET:
            field_dict["baselineWeightKg"] = baseline_weight_kg
        if baseline_body_fat_kg is not UNSET:
            field_dict["baselineBodyFatKg"] = baseline_body_fat_kg
        if baseline_body_fat_pct is not UNSET:
            field_dict["baselineBodyFatPct"] = baseline_body_fat_pct
        if baseline_muscle_mass_kg is not UNSET:
            field_dict["baselineMuscleMassKg"] = baseline_muscle_mass_kg
        if note is not UNSET:
            field_dict["note"] = note
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at
        if close_reason is not UNSET:
            field_dict["closeReason"] = close_reason
        if progress is not UNSET:
            field_dict["progress"] = progress

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.goal_progress_dto import GoalProgressDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        gym_profile_id = UUID(d.pop("gymProfileId"))




        branch_id = UUID(d.pop("branchId"))




        source = check_member_goal_dto_source(d.pop("source"))




        status = check_member_goal_dto_status(d.pop("status"))




        start_date = datetime.date.fromisoformat(d.pop("startDate"))




        target_date = datetime.date.fromisoformat(d.pop("targetDate"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        def _parse_enrollment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                enrollment_id_type_0 = UUID(data)



                return enrollment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        enrollment_id = _parse_enrollment_id(d.pop("enrollmentId", UNSET))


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


        def _parse_baseline_measurement_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                baseline_measurement_id_type_0 = UUID(data)



                return baseline_measurement_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        baseline_measurement_id = _parse_baseline_measurement_id(d.pop("baselineMeasurementId", UNSET))


        def _parse_baseline_measured_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                baseline_measured_at_type_0 = datetime.datetime.fromisoformat(data)



                return baseline_measured_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        baseline_measured_at = _parse_baseline_measured_at(d.pop("baselineMeasuredAt", UNSET))


        def _parse_baseline_weight_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        baseline_weight_kg = _parse_baseline_weight_kg(d.pop("baselineWeightKg", UNSET))


        def _parse_baseline_body_fat_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        baseline_body_fat_kg = _parse_baseline_body_fat_kg(d.pop("baselineBodyFatKg", UNSET))


        def _parse_baseline_body_fat_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        baseline_body_fat_pct = _parse_baseline_body_fat_pct(d.pop("baselineBodyFatPct", UNSET))


        def _parse_baseline_muscle_mass_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        baseline_muscle_mass_kg = _parse_baseline_muscle_mass_kg(d.pop("baselineMuscleMassKg", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closedAt", UNSET))


        def _parse_close_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        close_reason = _parse_close_reason(d.pop("closeReason", UNSET))


        _progress = d.pop("progress", UNSET)
        progress: GoalProgressDto | Unset
        if isinstance(_progress,  Unset):
            progress = UNSET
        else:
            progress = GoalProgressDto.from_dict(_progress)




        member_goal_dto = cls(
            id=id,
            gym_profile_id=gym_profile_id,
            branch_id=branch_id,
            source=source,
            status=status,
            start_date=start_date,
            target_date=target_date,
            created_at=created_at,
            enrollment_id=enrollment_id,
            target_weight_kg=target_weight_kg,
            target_body_fat_kg=target_body_fat_kg,
            target_body_fat_pct=target_body_fat_pct,
            target_muscle_mass_kg=target_muscle_mass_kg,
            baseline_measurement_id=baseline_measurement_id,
            baseline_measured_at=baseline_measured_at,
            baseline_weight_kg=baseline_weight_kg,
            baseline_body_fat_kg=baseline_body_fat_kg,
            baseline_body_fat_pct=baseline_body_fat_pct,
            baseline_muscle_mass_kg=baseline_muscle_mass_kg,
            note=note,
            closed_at=closed_at,
            close_reason=close_reason,
            progress=progress,
        )

        return member_goal_dto

