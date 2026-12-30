from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.training_week_point_dto import TrainingWeekPointDto





T = TypeVar("T", bound="TrainingSummaryDto")



@_attrs_define
class TrainingSummaryDto:
    

    total_sessions: int
    """ Tổng số buổi """
    sessions_last_7_days: int
    """ Số buổi tập trong 7 ngày qua """
    sessions_last_30_days: int
    """ Số buổi tập trong 30 ngày qua """
    current_day_streak: int
    """ Số ngày tập liên tiếp hiện tại """
    best_day_streak: int
    """ Số ngày tập liên tiếp dài nhất """
    current_week_streak: int
    """ Số tuần tập liên tiếp hiện tại """
    best_week_streak: int
    """ Số tuần tập liên tiếp dài nhất """
    total_volume_kg: float
    """ Tổng khối lượng tập, kg """
    total_duration_min: int
    """ Tổng thời gian tập, phút """
    personal_record_count: int
    """ Số kỷ lục cá nhân """
    weeks: list[TrainingWeekPointDto] | None
    """ Số liệu theo tuần """
    last_session_date: datetime.date | None | Unset = UNSET
    """ Ngày tập gần nhất """





    def to_dict(self) -> dict[str, Any]:
        from ..models.training_week_point_dto import TrainingWeekPointDto # noqa: PLC0415
        total_sessions = self.total_sessions

        sessions_last_7_days = self.sessions_last_7_days

        sessions_last_30_days = self.sessions_last_30_days

        current_day_streak = self.current_day_streak

        best_day_streak = self.best_day_streak

        current_week_streak = self.current_week_streak

        best_week_streak = self.best_week_streak

        total_volume_kg = self.total_volume_kg

        total_duration_min = self.total_duration_min

        personal_record_count = self.personal_record_count

        weeks: list[dict[str, Any]] | None
        if isinstance(self.weeks, list):
            weeks = []
            for weeks_type_0_item_data in self.weeks:
                weeks_type_0_item = weeks_type_0_item_data.to_dict()
                weeks.append(weeks_type_0_item)


        else:
            weeks = self.weeks

        last_session_date: None | str | Unset
        if isinstance(self.last_session_date, Unset):
            last_session_date = UNSET
        elif isinstance(self.last_session_date, datetime.date):
            last_session_date = self.last_session_date.isoformat()
        else:
            last_session_date = self.last_session_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "totalSessions": total_sessions,
            "sessionsLast7Days": sessions_last_7_days,
            "sessionsLast30Days": sessions_last_30_days,
            "currentDayStreak": current_day_streak,
            "bestDayStreak": best_day_streak,
            "currentWeekStreak": current_week_streak,
            "bestWeekStreak": best_week_streak,
            "totalVolumeKg": total_volume_kg,
            "totalDurationMin": total_duration_min,
            "personalRecordCount": personal_record_count,
            "weeks": weeks,
        })
        if last_session_date is not UNSET:
            field_dict["lastSessionDate"] = last_session_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.training_week_point_dto import TrainingWeekPointDto # noqa: PLC0415
        d = dict(src_dict)
        total_sessions = d.pop("totalSessions")

        sessions_last_7_days = d.pop("sessionsLast7Days")

        sessions_last_30_days = d.pop("sessionsLast30Days")

        current_day_streak = d.pop("currentDayStreak")

        best_day_streak = d.pop("bestDayStreak")

        current_week_streak = d.pop("currentWeekStreak")

        best_week_streak = d.pop("bestWeekStreak")

        total_volume_kg = d.pop("totalVolumeKg")

        total_duration_min = d.pop("totalDurationMin")

        personal_record_count = d.pop("personalRecordCount")

        def _parse_weeks(data: object) -> list[TrainingWeekPointDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                weeks_type_0 = []
                _weeks_type_0 = data
                for weeks_type_0_item_data in (_weeks_type_0):
                    weeks_type_0_item = TrainingWeekPointDto.from_dict(weeks_type_0_item_data)



                    weeks_type_0.append(weeks_type_0_item)

                return weeks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TrainingWeekPointDto] | None, data)

        weeks = _parse_weeks(d.pop("weeks"))


        def _parse_last_session_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_session_date_type_0 = datetime.date.fromisoformat(data)



                return last_session_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        last_session_date = _parse_last_session_date(d.pop("lastSessionDate", UNSET))


        training_summary_dto = cls(
            total_sessions=total_sessions,
            sessions_last_7_days=sessions_last_7_days,
            sessions_last_30_days=sessions_last_30_days,
            current_day_streak=current_day_streak,
            best_day_streak=best_day_streak,
            current_week_streak=current_week_streak,
            best_week_streak=best_week_streak,
            total_volume_kg=total_volume_kg,
            total_duration_min=total_duration_min,
            personal_record_count=personal_record_count,
            weeks=weeks,
            last_session_date=last_session_date,
        )

        return training_summary_dto

