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






T = TypeVar("T", bound="SportClassDto")



@_attrs_define
class SportClassDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    sport_type_id: UUID | Unset = UNSET
    """ Id môn thể thao """
    sport_type_name: None | str | Unset = UNSET
    """ Tên môn thể thao """
    coach_id: UUID | Unset = UNSET
    """ Id huấn luyện viên """
    coach_name: None | str | Unset = UNSET
    """ Tên huấn luyện viên """
    zone_id: None | Unset | UUID = UNSET
    """ Id khu sân """
    line_id: None | Unset | UUID = UNSET
    """ Id sân """
    line_name: None | str | Unset = UNSET
    """ Tên sân """
    capacity: int | Unset = UNSET
    """ Số học viên tối đa """
    price_per_session: float | None | Unset = UNSET
    """ Giá mỗi buổi, VND """
    price_per_course: float | None | Unset = UNSET
    """ Giá trọn khoá, VND """
    start_date: datetime.date | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | Unset = UNSET
    """ Ngày kết thúc """
    days_mask: int | Unset = UNSET
    """ Các ngày học trong tuần, cộng dồn: chủ nhật 1, thứ hai 2, thứ ba 4, thứ tư 8, thứ năm 16, thứ sáu 32, thứ
    bảy 64 """
    start_time: str | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: str | Unset = UNSET
    """ Giờ kết thúc """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    enrolled_count: int | Unset = UNSET
    """ Số học viên đã đăng ký """
    session_count: int | Unset = UNSET
    """ Số buổi """
    revenue_expected: float | Unset = UNSET
    """ Học phí phải thu, VND """
    revenue_collected: float | Unset = UNSET
    """ Học phí đã thu, VND """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        sport_type_id: str | Unset = UNSET
        if not isinstance(self.sport_type_id, Unset):
            sport_type_id = str(self.sport_type_id)

        sport_type_name: None | str | Unset
        if isinstance(self.sport_type_name, Unset):
            sport_type_name = UNSET
        else:
            sport_type_name = self.sport_type_name

        coach_id: str | Unset = UNSET
        if not isinstance(self.coach_id, Unset):
            coach_id = str(self.coach_id)

        coach_name: None | str | Unset
        if isinstance(self.coach_name, Unset):
            coach_name = UNSET
        else:
            coach_name = self.coach_name

        zone_id: None | str | Unset
        if isinstance(self.zone_id, Unset):
            zone_id = UNSET
        elif isinstance(self.zone_id, UUID):
            zone_id = str(self.zone_id)
        else:
            zone_id = self.zone_id

        line_id: None | str | Unset
        if isinstance(self.line_id, Unset):
            line_id = UNSET
        elif isinstance(self.line_id, UUID):
            line_id = str(self.line_id)
        else:
            line_id = self.line_id

        line_name: None | str | Unset
        if isinstance(self.line_name, Unset):
            line_name = UNSET
        else:
            line_name = self.line_name

        capacity = self.capacity

        price_per_session: float | None | Unset
        if isinstance(self.price_per_session, Unset):
            price_per_session = UNSET
        else:
            price_per_session = self.price_per_session

        price_per_course: float | None | Unset
        if isinstance(self.price_per_course, Unset):
            price_per_course = UNSET
        else:
            price_per_course = self.price_per_course

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
            start_date = self.start_date.isoformat()

        end_date: str | Unset = UNSET
        if not isinstance(self.end_date, Unset):
            end_date = self.end_date.isoformat()

        days_mask = self.days_mask

        start_time = self.start_time

        end_time = self.end_time

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        enrolled_count = self.enrolled_count

        session_count = self.session_count

        revenue_expected = self.revenue_expected

        revenue_collected = self.revenue_collected


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if sport_type_id is not UNSET:
            field_dict["sportTypeId"] = sport_type_id
        if sport_type_name is not UNSET:
            field_dict["sportTypeName"] = sport_type_name
        if coach_id is not UNSET:
            field_dict["coachId"] = coach_id
        if coach_name is not UNSET:
            field_dict["coachName"] = coach_name
        if zone_id is not UNSET:
            field_dict["zoneId"] = zone_id
        if line_id is not UNSET:
            field_dict["lineId"] = line_id
        if line_name is not UNSET:
            field_dict["lineName"] = line_name
        if capacity is not UNSET:
            field_dict["capacity"] = capacity
        if price_per_session is not UNSET:
            field_dict["pricePerSession"] = price_per_session
        if price_per_course is not UNSET:
            field_dict["pricePerCourse"] = price_per_course
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if days_mask is not UNSET:
            field_dict["daysMask"] = days_mask
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if status is not UNSET:
            field_dict["status"] = status
        if note is not UNSET:
            field_dict["note"] = note
        if enrolled_count is not UNSET:
            field_dict["enrolledCount"] = enrolled_count
        if session_count is not UNSET:
            field_dict["sessionCount"] = session_count
        if revenue_expected is not UNSET:
            field_dict["revenueExpected"] = revenue_expected
        if revenue_collected is not UNSET:
            field_dict["revenueCollected"] = revenue_collected

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _sport_type_id = d.pop("sportTypeId", UNSET)
        sport_type_id: UUID | Unset
        if isinstance(_sport_type_id,  Unset):
            sport_type_id = UNSET
        else:
            sport_type_id = UUID(_sport_type_id)




        def _parse_sport_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sport_type_name = _parse_sport_type_name(d.pop("sportTypeName", UNSET))


        _coach_id = d.pop("coachId", UNSET)
        coach_id: UUID | Unset
        if isinstance(_coach_id,  Unset):
            coach_id = UNSET
        else:
            coach_id = UUID(_coach_id)




        def _parse_coach_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        coach_name = _parse_coach_name(d.pop("coachName", UNSET))


        def _parse_zone_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                zone_id_type_0 = UUID(data)



                return zone_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        zone_id = _parse_zone_id(d.pop("zoneId", UNSET))


        def _parse_line_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                line_id_type_0 = UUID(data)



                return line_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        line_id = _parse_line_id(d.pop("lineId", UNSET))


        def _parse_line_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        line_name = _parse_line_name(d.pop("lineName", UNSET))


        capacity = d.pop("capacity", UNSET)

        def _parse_price_per_session(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_per_session = _parse_price_per_session(d.pop("pricePerSession", UNSET))


        def _parse_price_per_course(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_per_course = _parse_price_per_course(d.pop("pricePerCourse", UNSET))


        _start_date = d.pop("startDate", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date,  Unset):
            start_date = UNSET
        else:
            start_date = datetime.date.fromisoformat(_start_date)




        _end_date = d.pop("endDate", UNSET)
        end_date: datetime.date | Unset
        if isinstance(_end_date,  Unset):
            end_date = UNSET
        else:
            end_date = datetime.date.fromisoformat(_end_date)




        days_mask = d.pop("daysMask", UNSET)

        start_time = d.pop("startTime", UNSET)

        end_time = d.pop("endTime", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        enrolled_count = d.pop("enrolledCount", UNSET)

        session_count = d.pop("sessionCount", UNSET)

        revenue_expected = d.pop("revenueExpected", UNSET)

        revenue_collected = d.pop("revenueCollected", UNSET)

        sport_class_dto = cls(
            id=id,
            branch_id=branch_id,
            code=code,
            name=name,
            sport_type_id=sport_type_id,
            sport_type_name=sport_type_name,
            coach_id=coach_id,
            coach_name=coach_name,
            zone_id=zone_id,
            line_id=line_id,
            line_name=line_name,
            capacity=capacity,
            price_per_session=price_per_session,
            price_per_course=price_per_course,
            start_date=start_date,
            end_date=end_date,
            days_mask=days_mask,
            start_time=start_time,
            end_time=end_time,
            status=status,
            note=note,
            enrolled_count=enrolled_count,
            session_count=session_count,
            revenue_expected=revenue_expected,
            revenue_collected=revenue_collected,
        )

        return sport_class_dto

