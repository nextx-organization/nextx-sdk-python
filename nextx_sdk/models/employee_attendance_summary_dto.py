from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.attendance_summary_item_dto import AttendanceSummaryItemDto
  from ..models.daily_detail_dto import DailyDetailDto
  from ..models.employee_month_anomaly_dto import EmployeeMonthAnomalyDto
  from ..models.employee_month_leave_dto import EmployeeMonthLeaveDto





T = TypeVar("T", bound="EmployeeAttendanceSummaryDto")



@_attrs_define
class EmployeeAttendanceSummaryDto:
    

    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    year: int | Unset = UNSET
    """ Năm """
    month: int | Unset = UNSET
    """ Tháng, 1 đến 12 """
    summary: AttendanceSummaryItemDto | Unset = UNSET
    daily_details: list[DailyDetailDto] | None | Unset = UNSET
    """ Chi tiết theo ngày """
    leave_requests: list[EmployeeMonthLeaveDto] | None | Unset = UNSET
    """ Các đơn nghỉ """
    anomalies: list[EmployeeMonthAnomalyDto] | None | Unset = UNSET
    """ Các điểm bất thường """





    def to_dict(self) -> dict[str, Any]:
        from ..models.attendance_summary_item_dto import AttendanceSummaryItemDto # noqa: PLC0415
        from ..models.daily_detail_dto import DailyDetailDto # noqa: PLC0415
        from ..models.employee_month_anomaly_dto import EmployeeMonthAnomalyDto # noqa: PLC0415
        from ..models.employee_month_leave_dto import EmployeeMonthLeaveDto # noqa: PLC0415
        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

        employee_code: None | str | Unset
        if isinstance(self.employee_code, Unset):
            employee_code = UNSET
        else:
            employee_code = self.employee_code

        year = self.year

        month = self.month

        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        daily_details: list[dict[str, Any]] | None | Unset
        if isinstance(self.daily_details, Unset):
            daily_details = UNSET
        elif isinstance(self.daily_details, list):
            daily_details = []
            for daily_details_type_0_item_data in self.daily_details:
                daily_details_type_0_item = daily_details_type_0_item_data.to_dict()
                daily_details.append(daily_details_type_0_item)


        else:
            daily_details = self.daily_details

        leave_requests: list[dict[str, Any]] | None | Unset
        if isinstance(self.leave_requests, Unset):
            leave_requests = UNSET
        elif isinstance(self.leave_requests, list):
            leave_requests = []
            for leave_requests_type_0_item_data in self.leave_requests:
                leave_requests_type_0_item = leave_requests_type_0_item_data.to_dict()
                leave_requests.append(leave_requests_type_0_item)


        else:
            leave_requests = self.leave_requests

        anomalies: list[dict[str, Any]] | None | Unset
        if isinstance(self.anomalies, Unset):
            anomalies = UNSET
        elif isinstance(self.anomalies, list):
            anomalies = []
            for anomalies_type_0_item_data in self.anomalies:
                anomalies_type_0_item = anomalies_type_0_item_data.to_dict()
                anomalies.append(anomalies_type_0_item)


        else:
            anomalies = self.anomalies


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if employee_code is not UNSET:
            field_dict["employeeCode"] = employee_code
        if year is not UNSET:
            field_dict["year"] = year
        if month is not UNSET:
            field_dict["month"] = month
        if summary is not UNSET:
            field_dict["summary"] = summary
        if daily_details is not UNSET:
            field_dict["dailyDetails"] = daily_details
        if leave_requests is not UNSET:
            field_dict["leaveRequests"] = leave_requests
        if anomalies is not UNSET:
            field_dict["anomalies"] = anomalies

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attendance_summary_item_dto import AttendanceSummaryItemDto # noqa: PLC0415
        from ..models.daily_detail_dto import DailyDetailDto # noqa: PLC0415
        from ..models.employee_month_anomaly_dto import EmployeeMonthAnomalyDto # noqa: PLC0415
        from ..models.employee_month_leave_dto import EmployeeMonthLeaveDto # noqa: PLC0415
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


        year = d.pop("year", UNSET)

        month = d.pop("month", UNSET)

        _summary = d.pop("summary", UNSET)
        summary: AttendanceSummaryItemDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = AttendanceSummaryItemDto.from_dict(_summary)




        def _parse_daily_details(data: object) -> list[DailyDetailDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                daily_details_type_0 = []
                _daily_details_type_0 = data
                for daily_details_type_0_item_data in (_daily_details_type_0):
                    daily_details_type_0_item = DailyDetailDto.from_dict(daily_details_type_0_item_data)



                    daily_details_type_0.append(daily_details_type_0_item)

                return daily_details_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DailyDetailDto] | None | Unset, data)

        daily_details = _parse_daily_details(d.pop("dailyDetails", UNSET))


        def _parse_leave_requests(data: object) -> list[EmployeeMonthLeaveDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                leave_requests_type_0 = []
                _leave_requests_type_0 = data
                for leave_requests_type_0_item_data in (_leave_requests_type_0):
                    leave_requests_type_0_item = EmployeeMonthLeaveDto.from_dict(leave_requests_type_0_item_data)



                    leave_requests_type_0.append(leave_requests_type_0_item)

                return leave_requests_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EmployeeMonthLeaveDto] | None | Unset, data)

        leave_requests = _parse_leave_requests(d.pop("leaveRequests", UNSET))


        def _parse_anomalies(data: object) -> list[EmployeeMonthAnomalyDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                anomalies_type_0 = []
                _anomalies_type_0 = data
                for anomalies_type_0_item_data in (_anomalies_type_0):
                    anomalies_type_0_item = EmployeeMonthAnomalyDto.from_dict(anomalies_type_0_item_data)



                    anomalies_type_0.append(anomalies_type_0_item)

                return anomalies_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[EmployeeMonthAnomalyDto] | None | Unset, data)

        anomalies = _parse_anomalies(d.pop("anomalies", UNSET))


        employee_attendance_summary_dto = cls(
            employee_id=employee_id,
            employee_code=employee_code,
            year=year,
            month=month,
            summary=summary,
            daily_details=daily_details,
            leave_requests=leave_requests,
            anomalies=anomalies,
        )

        return employee_attendance_summary_dto

