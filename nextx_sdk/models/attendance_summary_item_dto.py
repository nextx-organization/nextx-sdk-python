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
  from ..models.attendance_summary_item_dto_symbol_counts_type_0 import AttendanceSummaryItemDtoSymbolCountsType0





T = TypeVar("T", bound="AttendanceSummaryItemDto")



@_attrs_define
class AttendanceSummaryItemDto:
    

    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    employee_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    standard_workdays: int | Unset = UNSET
    """ Số công chuẩn """
    standard_work_hours: int | Unset = UNSET
    """ Số giờ công chuẩn """
    actual_workdays_full: float | Unset = UNSET
    """ Công thực tế sau thử việc """
    actual_workdays_probation: float | Unset = UNSET
    """ Công thực tế lúc thử việc """
    late_minutes: int | Unset = UNSET
    """ Số phút đi trễ """
    early_leave_minutes: int | Unset = UNSET
    """ Số phút về sớm """
    late_early_count: int | Unset = UNSET
    """ Số lần đi trễ, về sớm """
    night_shift_hours: float | Unset = UNSET
    """ Giờ làm ca đêm """
    ot_weekday_day: float | Unset = UNSET
    """ Làm thêm ngày thường, ban ngày """
    ot_weekday_night: float | Unset = UNSET
    """ Làm thêm ngày thường, ban đêm """
    ot_weekend_day: float | Unset = UNSET
    """ Làm thêm ngày nghỉ tuần, ban ngày """
    ot_weekend_night: float | Unset = UNSET
    """ Làm thêm ngày nghỉ tuần, ban đêm """
    ot_holiday_day: float | Unset = UNSET
    """ Làm thêm ngày lễ, ban ngày """
    ot_holiday_night: float | Unset = UNSET
    """ Làm thêm ngày lễ, ban đêm """
    paid_workdays: float | Unset = UNSET
    """ Số công hưởng lương """
    remaining_annual_leave: float | Unset = UNSET
    """ Số ngày phép năm còn lại """
    remaining_mp_leave: float | Unset = UNSET
    ro_sa_days: float | Unset = UNSET
    ot_weekday_day_probation: float | Unset = UNSET
    """ Làm thêm ngày thường, ban ngày, lúc thử việc """
    ot_weekday_night_probation: float | Unset = UNSET
    """ Làm thêm ngày thường, ban đêm, lúc thử việc """
    ot_weekend_day_probation: float | Unset = UNSET
    """ Làm thêm ngày nghỉ tuần, ban ngày, lúc thử việc """
    ot_weekend_night_probation: float | Unset = UNSET
    """ Làm thêm ngày nghỉ tuần, ban đêm, lúc thử việc """
    ot_holiday_day_probation: float | Unset = UNSET
    """ Làm thêm ngày lễ, ban ngày, lúc thử việc """
    ot_holiday_night_probation: float | Unset = UNSET
    """ Làm thêm ngày lễ, ban đêm, lúc thử việc """
    f_days: float | Unset = UNSET
    kp_days: float | Unset = UNSET
    sa_days: float | Unset = UNSET
    ro_days: float | Unset = UNSET
    mp_days: float | Unset = UNSET
    unpaid_leave_days_full: float | Unset = UNSET
    """ Số ngày nghỉ không lương sau thử việc """
    unpaid_leave_days_probation: float | Unset = UNSET
    """ Số ngày nghỉ không lương lúc thử việc """
    employee_status: None | str | Unset = UNSET
    """ Trạng thái nhân viên """
    department: None | str | Unset = UNSET
    """ Phòng ban """
    position: None | str | Unset = UNSET
    """ Chức vụ """
    join_date: datetime.date | None | Unset = UNSET
    """ Ngày vào làm """
    symbol_counts: AttendanceSummaryItemDtoSymbolCountsType0 | None | Unset = UNSET
    """ Số ngày theo từng ký hiệu công """
    photo_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """
    contract_signed_date: datetime.date | None | Unset = UNSET
    """ Ngày ký hợp đồng """
    contract_end_date: datetime.date | None | Unset = UNSET
    """ Ngày hết hợp đồng """
    ot_actual_minutes: int | Unset = UNSET
    """ Số phút làm thêm thực tế """
    ot_qualified_minutes: int | Unset = UNSET
    """ Số phút làm thêm được tính """
    ot_shortfall_minutes: int | Unset = UNSET
    """ Số phút làm thêm còn thiếu """
    ot_threshold_met: bool | None | Unset = UNSET
    """ Đủ mức tối thiểu để tính làm thêm """





    def to_dict(self) -> dict[str, Any]:
        from ..models.attendance_summary_item_dto_symbol_counts_type_0 import AttendanceSummaryItemDtoSymbolCountsType0 # noqa: PLC0415
        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

        employee_code: None | str | Unset
        if isinstance(self.employee_code, Unset):
            employee_code = UNSET
        else:
            employee_code = self.employee_code

        employee_name: None | str | Unset
        if isinstance(self.employee_name, Unset):
            employee_name = UNSET
        else:
            employee_name = self.employee_name

        standard_workdays = self.standard_workdays

        standard_work_hours = self.standard_work_hours

        actual_workdays_full = self.actual_workdays_full

        actual_workdays_probation = self.actual_workdays_probation

        late_minutes = self.late_minutes

        early_leave_minutes = self.early_leave_minutes

        late_early_count = self.late_early_count

        night_shift_hours = self.night_shift_hours

        ot_weekday_day = self.ot_weekday_day

        ot_weekday_night = self.ot_weekday_night

        ot_weekend_day = self.ot_weekend_day

        ot_weekend_night = self.ot_weekend_night

        ot_holiday_day = self.ot_holiday_day

        ot_holiday_night = self.ot_holiday_night

        paid_workdays = self.paid_workdays

        remaining_annual_leave = self.remaining_annual_leave

        remaining_mp_leave = self.remaining_mp_leave

        ro_sa_days = self.ro_sa_days

        ot_weekday_day_probation = self.ot_weekday_day_probation

        ot_weekday_night_probation = self.ot_weekday_night_probation

        ot_weekend_day_probation = self.ot_weekend_day_probation

        ot_weekend_night_probation = self.ot_weekend_night_probation

        ot_holiday_day_probation = self.ot_holiday_day_probation

        ot_holiday_night_probation = self.ot_holiday_night_probation

        f_days = self.f_days

        kp_days = self.kp_days

        sa_days = self.sa_days

        ro_days = self.ro_days

        mp_days = self.mp_days

        unpaid_leave_days_full = self.unpaid_leave_days_full

        unpaid_leave_days_probation = self.unpaid_leave_days_probation

        employee_status: None | str | Unset
        if isinstance(self.employee_status, Unset):
            employee_status = UNSET
        else:
            employee_status = self.employee_status

        department: None | str | Unset
        if isinstance(self.department, Unset):
            department = UNSET
        else:
            department = self.department

        position: None | str | Unset
        if isinstance(self.position, Unset):
            position = UNSET
        else:
            position = self.position

        join_date: None | str | Unset
        if isinstance(self.join_date, Unset):
            join_date = UNSET
        elif isinstance(self.join_date, datetime.date):
            join_date = self.join_date.isoformat()
        else:
            join_date = self.join_date

        symbol_counts: dict[str, Any] | None | Unset
        if isinstance(self.symbol_counts, Unset):
            symbol_counts = UNSET
        elif isinstance(self.symbol_counts, AttendanceSummaryItemDtoSymbolCountsType0):
            symbol_counts = self.symbol_counts.to_dict()
        else:
            symbol_counts = self.symbol_counts

        photo_url: None | str | Unset
        if isinstance(self.photo_url, Unset):
            photo_url = UNSET
        else:
            photo_url = self.photo_url

        contract_signed_date: None | str | Unset
        if isinstance(self.contract_signed_date, Unset):
            contract_signed_date = UNSET
        elif isinstance(self.contract_signed_date, datetime.date):
            contract_signed_date = self.contract_signed_date.isoformat()
        else:
            contract_signed_date = self.contract_signed_date

        contract_end_date: None | str | Unset
        if isinstance(self.contract_end_date, Unset):
            contract_end_date = UNSET
        elif isinstance(self.contract_end_date, datetime.date):
            contract_end_date = self.contract_end_date.isoformat()
        else:
            contract_end_date = self.contract_end_date

        ot_actual_minutes = self.ot_actual_minutes

        ot_qualified_minutes = self.ot_qualified_minutes

        ot_shortfall_minutes = self.ot_shortfall_minutes

        ot_threshold_met: bool | None | Unset
        if isinstance(self.ot_threshold_met, Unset):
            ot_threshold_met = UNSET
        else:
            ot_threshold_met = self.ot_threshold_met


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if employee_code is not UNSET:
            field_dict["employeeCode"] = employee_code
        if employee_name is not UNSET:
            field_dict["employeeName"] = employee_name
        if standard_workdays is not UNSET:
            field_dict["standardWorkdays"] = standard_workdays
        if standard_work_hours is not UNSET:
            field_dict["standardWorkHours"] = standard_work_hours
        if actual_workdays_full is not UNSET:
            field_dict["actualWorkdaysFull"] = actual_workdays_full
        if actual_workdays_probation is not UNSET:
            field_dict["actualWorkdaysProbation"] = actual_workdays_probation
        if late_minutes is not UNSET:
            field_dict["lateMinutes"] = late_minutes
        if early_leave_minutes is not UNSET:
            field_dict["earlyLeaveMinutes"] = early_leave_minutes
        if late_early_count is not UNSET:
            field_dict["lateEarlyCount"] = late_early_count
        if night_shift_hours is not UNSET:
            field_dict["nightShiftHours"] = night_shift_hours
        if ot_weekday_day is not UNSET:
            field_dict["otWeekdayDay"] = ot_weekday_day
        if ot_weekday_night is not UNSET:
            field_dict["otWeekdayNight"] = ot_weekday_night
        if ot_weekend_day is not UNSET:
            field_dict["otWeekendDay"] = ot_weekend_day
        if ot_weekend_night is not UNSET:
            field_dict["otWeekendNight"] = ot_weekend_night
        if ot_holiday_day is not UNSET:
            field_dict["otHolidayDay"] = ot_holiday_day
        if ot_holiday_night is not UNSET:
            field_dict["otHolidayNight"] = ot_holiday_night
        if paid_workdays is not UNSET:
            field_dict["paidWorkdays"] = paid_workdays
        if remaining_annual_leave is not UNSET:
            field_dict["remainingAnnualLeave"] = remaining_annual_leave
        if remaining_mp_leave is not UNSET:
            field_dict["remainingMpLeave"] = remaining_mp_leave
        if ro_sa_days is not UNSET:
            field_dict["roSaDays"] = ro_sa_days
        if ot_weekday_day_probation is not UNSET:
            field_dict["otWeekdayDayProbation"] = ot_weekday_day_probation
        if ot_weekday_night_probation is not UNSET:
            field_dict["otWeekdayNightProbation"] = ot_weekday_night_probation
        if ot_weekend_day_probation is not UNSET:
            field_dict["otWeekendDayProbation"] = ot_weekend_day_probation
        if ot_weekend_night_probation is not UNSET:
            field_dict["otWeekendNightProbation"] = ot_weekend_night_probation
        if ot_holiday_day_probation is not UNSET:
            field_dict["otHolidayDayProbation"] = ot_holiday_day_probation
        if ot_holiday_night_probation is not UNSET:
            field_dict["otHolidayNightProbation"] = ot_holiday_night_probation
        if f_days is not UNSET:
            field_dict["fDays"] = f_days
        if kp_days is not UNSET:
            field_dict["kpDays"] = kp_days
        if sa_days is not UNSET:
            field_dict["saDays"] = sa_days
        if ro_days is not UNSET:
            field_dict["roDays"] = ro_days
        if mp_days is not UNSET:
            field_dict["mpDays"] = mp_days
        if unpaid_leave_days_full is not UNSET:
            field_dict["unpaidLeaveDaysFull"] = unpaid_leave_days_full
        if unpaid_leave_days_probation is not UNSET:
            field_dict["unpaidLeaveDaysProbation"] = unpaid_leave_days_probation
        if employee_status is not UNSET:
            field_dict["employeeStatus"] = employee_status
        if department is not UNSET:
            field_dict["department"] = department
        if position is not UNSET:
            field_dict["position"] = position
        if join_date is not UNSET:
            field_dict["joinDate"] = join_date
        if symbol_counts is not UNSET:
            field_dict["symbolCounts"] = symbol_counts
        if photo_url is not UNSET:
            field_dict["photoUrl"] = photo_url
        if contract_signed_date is not UNSET:
            field_dict["contractSignedDate"] = contract_signed_date
        if contract_end_date is not UNSET:
            field_dict["contractEndDate"] = contract_end_date
        if ot_actual_minutes is not UNSET:
            field_dict["otActualMinutes"] = ot_actual_minutes
        if ot_qualified_minutes is not UNSET:
            field_dict["otQualifiedMinutes"] = ot_qualified_minutes
        if ot_shortfall_minutes is not UNSET:
            field_dict["otShortfallMinutes"] = ot_shortfall_minutes
        if ot_threshold_met is not UNSET:
            field_dict["otThresholdMet"] = ot_threshold_met

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attendance_summary_item_dto_symbol_counts_type_0 import AttendanceSummaryItemDtoSymbolCountsType0 # noqa: PLC0415
        d = dict(src_dict)
        _employee_id = d.pop("employeeId", UNSET)
        employee_id: UUID | Unset
        if isinstance(_employee_id,  Unset):
            employee_id = UNSET
        else:
            employee_id = UUID(_employee_id)




        def _parse_employee_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_code = _parse_employee_code(d.pop("employeeCode", UNSET))


        def _parse_employee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_name = _parse_employee_name(d.pop("employeeName", UNSET))


        standard_workdays = d.pop("standardWorkdays", UNSET)

        standard_work_hours = d.pop("standardWorkHours", UNSET)

        actual_workdays_full = d.pop("actualWorkdaysFull", UNSET)

        actual_workdays_probation = d.pop("actualWorkdaysProbation", UNSET)

        late_minutes = d.pop("lateMinutes", UNSET)

        early_leave_minutes = d.pop("earlyLeaveMinutes", UNSET)

        late_early_count = d.pop("lateEarlyCount", UNSET)

        night_shift_hours = d.pop("nightShiftHours", UNSET)

        ot_weekday_day = d.pop("otWeekdayDay", UNSET)

        ot_weekday_night = d.pop("otWeekdayNight", UNSET)

        ot_weekend_day = d.pop("otWeekendDay", UNSET)

        ot_weekend_night = d.pop("otWeekendNight", UNSET)

        ot_holiday_day = d.pop("otHolidayDay", UNSET)

        ot_holiday_night = d.pop("otHolidayNight", UNSET)

        paid_workdays = d.pop("paidWorkdays", UNSET)

        remaining_annual_leave = d.pop("remainingAnnualLeave", UNSET)

        remaining_mp_leave = d.pop("remainingMpLeave", UNSET)

        ro_sa_days = d.pop("roSaDays", UNSET)

        ot_weekday_day_probation = d.pop("otWeekdayDayProbation", UNSET)

        ot_weekday_night_probation = d.pop("otWeekdayNightProbation", UNSET)

        ot_weekend_day_probation = d.pop("otWeekendDayProbation", UNSET)

        ot_weekend_night_probation = d.pop("otWeekendNightProbation", UNSET)

        ot_holiday_day_probation = d.pop("otHolidayDayProbation", UNSET)

        ot_holiday_night_probation = d.pop("otHolidayNightProbation", UNSET)

        f_days = d.pop("fDays", UNSET)

        kp_days = d.pop("kpDays", UNSET)

        sa_days = d.pop("saDays", UNSET)

        ro_days = d.pop("roDays", UNSET)

        mp_days = d.pop("mpDays", UNSET)

        unpaid_leave_days_full = d.pop("unpaidLeaveDaysFull", UNSET)

        unpaid_leave_days_probation = d.pop("unpaidLeaveDaysProbation", UNSET)

        def _parse_employee_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_status = _parse_employee_status(d.pop("employeeStatus", UNSET))


        def _parse_department(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        department = _parse_department(d.pop("department", UNSET))


        def _parse_position(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        position = _parse_position(d.pop("position", UNSET))


        def _parse_join_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                join_date_type_0 = datetime.date.fromisoformat(data)



                return join_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        join_date = _parse_join_date(d.pop("joinDate", UNSET))


        def _parse_symbol_counts(data: object) -> AttendanceSummaryItemDtoSymbolCountsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                symbol_counts_type_0 = AttendanceSummaryItemDtoSymbolCountsType0.from_dict(data)



                return symbol_counts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AttendanceSummaryItemDtoSymbolCountsType0 | None | Unset, data)

        symbol_counts = _parse_symbol_counts(d.pop("symbolCounts", UNSET))


        def _parse_photo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo_url = _parse_photo_url(d.pop("photoUrl", UNSET))


        def _parse_contract_signed_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_signed_date_type_0 = datetime.date.fromisoformat(data)



                return contract_signed_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        contract_signed_date = _parse_contract_signed_date(d.pop("contractSignedDate", UNSET))


        def _parse_contract_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_end_date_type_0 = datetime.date.fromisoformat(data)



                return contract_end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        contract_end_date = _parse_contract_end_date(d.pop("contractEndDate", UNSET))


        ot_actual_minutes = d.pop("otActualMinutes", UNSET)

        ot_qualified_minutes = d.pop("otQualifiedMinutes", UNSET)

        ot_shortfall_minutes = d.pop("otShortfallMinutes", UNSET)

        def _parse_ot_threshold_met(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        ot_threshold_met = _parse_ot_threshold_met(d.pop("otThresholdMet", UNSET))


        attendance_summary_item_dto = cls(
            employee_id=employee_id,
            employee_code=employee_code,
            employee_name=employee_name,
            standard_workdays=standard_workdays,
            standard_work_hours=standard_work_hours,
            actual_workdays_full=actual_workdays_full,
            actual_workdays_probation=actual_workdays_probation,
            late_minutes=late_minutes,
            early_leave_minutes=early_leave_minutes,
            late_early_count=late_early_count,
            night_shift_hours=night_shift_hours,
            ot_weekday_day=ot_weekday_day,
            ot_weekday_night=ot_weekday_night,
            ot_weekend_day=ot_weekend_day,
            ot_weekend_night=ot_weekend_night,
            ot_holiday_day=ot_holiday_day,
            ot_holiday_night=ot_holiday_night,
            paid_workdays=paid_workdays,
            remaining_annual_leave=remaining_annual_leave,
            remaining_mp_leave=remaining_mp_leave,
            ro_sa_days=ro_sa_days,
            ot_weekday_day_probation=ot_weekday_day_probation,
            ot_weekday_night_probation=ot_weekday_night_probation,
            ot_weekend_day_probation=ot_weekend_day_probation,
            ot_weekend_night_probation=ot_weekend_night_probation,
            ot_holiday_day_probation=ot_holiday_day_probation,
            ot_holiday_night_probation=ot_holiday_night_probation,
            f_days=f_days,
            kp_days=kp_days,
            sa_days=sa_days,
            ro_days=ro_days,
            mp_days=mp_days,
            unpaid_leave_days_full=unpaid_leave_days_full,
            unpaid_leave_days_probation=unpaid_leave_days_probation,
            employee_status=employee_status,
            department=department,
            position=position,
            join_date=join_date,
            symbol_counts=symbol_counts,
            photo_url=photo_url,
            contract_signed_date=contract_signed_date,
            contract_end_date=contract_end_date,
            ot_actual_minutes=ot_actual_minutes,
            ot_qualified_minutes=ot_qualified_minutes,
            ot_shortfall_minutes=ot_shortfall_minutes,
            ot_threshold_met=ot_threshold_met,
        )

        return attendance_summary_item_dto

