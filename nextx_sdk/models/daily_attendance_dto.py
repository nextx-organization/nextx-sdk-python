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
  from ..models.segment_attendance_dto import SegmentAttendanceDto





T = TypeVar("T", bound="DailyAttendanceDto")



@_attrs_define
class DailyAttendanceDto:
    

    assignment_id: UUID
    """ Id lượt xếp ca, toàn số 0 khi chấm công ngoài ca """
    staff_profile_id: UUID
    """ Id nhân viên phòng tập """
    staff_name: None | str
    """ Tên nhân viên """
    shift_name: None | str
    """ Tên ca """
    shift_color: None | str
    """ Màu của ca """
    work_date: datetime.date
    """ Ngày làm """
    assignment_status: None | str
    """ Tình trạng xếp ca: `SCHEDULED`, `ABSENT`, `CANCELLED`, `OUT_OF_SHIFT` """
    segments: list[SegmentAttendanceDto] | None
    """ Các khung giờ trong ca """
    source: None | str
    """ Nguồn chấm công: `SCHEDULED` theo ca, `OUT_OF_SHIFT` ngoài ca, `WINDOW_MISMATCH` quẹt lệch giờ ca """
    check_in_at: datetime.datetime | None | Unset = UNSET
    """ Giờ vào đầu tiên """
    check_out_at: datetime.datetime | None | Unset = UNSET
    """ Giờ ra cuối cùng """
    total_minutes: int | None | Unset = UNSET
    """ Tổng số phút làm việc, `null` khi thiếu giờ ra """





    def to_dict(self) -> dict[str, Any]:
        from ..models.segment_attendance_dto import SegmentAttendanceDto # noqa: PLC0415
        assignment_id = str(self.assignment_id)

        staff_profile_id = str(self.staff_profile_id)

        staff_name: None | str
        staff_name = self.staff_name

        shift_name: None | str
        shift_name = self.shift_name

        shift_color: None | str
        shift_color = self.shift_color

        work_date = self.work_date.isoformat()

        assignment_status: None | str
        assignment_status = self.assignment_status

        segments: list[dict[str, Any]] | None
        if isinstance(self.segments, list):
            segments = []
            for segments_type_0_item_data in self.segments:
                segments_type_0_item = segments_type_0_item_data.to_dict()
                segments.append(segments_type_0_item)


        else:
            segments = self.segments

        source: None | str
        source = self.source

        check_in_at: None | str | Unset
        if isinstance(self.check_in_at, Unset):
            check_in_at = UNSET
        elif isinstance(self.check_in_at, datetime.datetime):
            check_in_at = self.check_in_at.isoformat()
        else:
            check_in_at = self.check_in_at

        check_out_at: None | str | Unset
        if isinstance(self.check_out_at, Unset):
            check_out_at = UNSET
        elif isinstance(self.check_out_at, datetime.datetime):
            check_out_at = self.check_out_at.isoformat()
        else:
            check_out_at = self.check_out_at

        total_minutes: int | None | Unset
        if isinstance(self.total_minutes, Unset):
            total_minutes = UNSET
        else:
            total_minutes = self.total_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "assignmentId": assignment_id,
            "staffProfileId": staff_profile_id,
            "staffName": staff_name,
            "shiftName": shift_name,
            "shiftColor": shift_color,
            "workDate": work_date,
            "assignmentStatus": assignment_status,
            "segments": segments,
            "source": source,
        })
        if check_in_at is not UNSET:
            field_dict["checkInAt"] = check_in_at
        if check_out_at is not UNSET:
            field_dict["checkOutAt"] = check_out_at
        if total_minutes is not UNSET:
            field_dict["totalMinutes"] = total_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.segment_attendance_dto import SegmentAttendanceDto # noqa: PLC0415
        d = dict(src_dict)
        assignment_id = UUID(d.pop("assignmentId"))




        staff_profile_id = UUID(d.pop("staffProfileId"))




        def _parse_staff_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        staff_name = _parse_staff_name(d.pop("staffName"))


        def _parse_shift_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        shift_name = _parse_shift_name(d.pop("shiftName"))


        def _parse_shift_color(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        shift_color = _parse_shift_color(d.pop("shiftColor"))


        work_date = datetime.date.fromisoformat(d.pop("workDate"))




        def _parse_assignment_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        assignment_status = _parse_assignment_status(d.pop("assignmentStatus"))


        def _parse_segments(data: object) -> list[SegmentAttendanceDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                segments_type_0 = []
                _segments_type_0 = data
                for segments_type_0_item_data in (_segments_type_0):
                    segments_type_0_item = SegmentAttendanceDto.from_dict(segments_type_0_item_data)



                    segments_type_0.append(segments_type_0_item)

                return segments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SegmentAttendanceDto] | None, data)

        segments = _parse_segments(d.pop("segments"))


        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))


        def _parse_check_in_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                check_in_at_type_0 = datetime.datetime.fromisoformat(data)



                return check_in_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        check_in_at = _parse_check_in_at(d.pop("checkInAt", UNSET))


        def _parse_check_out_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                check_out_at_type_0 = datetime.datetime.fromisoformat(data)



                return check_out_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        check_out_at = _parse_check_out_at(d.pop("checkOutAt", UNSET))


        def _parse_total_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_minutes = _parse_total_minutes(d.pop("totalMinutes", UNSET))


        daily_attendance_dto = cls(
            assignment_id=assignment_id,
            staff_profile_id=staff_profile_id,
            staff_name=staff_name,
            shift_name=shift_name,
            shift_color=shift_color,
            work_date=work_date,
            assignment_status=assignment_status,
            segments=segments,
            source=source,
            check_in_at=check_in_at,
            check_out_at=check_out_at,
            total_minutes=total_minutes,
        )

        return daily_attendance_dto

