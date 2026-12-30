from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ActivityImpactSnapshotDto")



@_attrs_define
class ActivityImpactSnapshotDto:
    

    total_value: float
    """ Tổng giá trị, VND """
    debt: float
    """ Nợ còn lại, VND """
    package_name: None | str | Unset = UNSET
    """ Tên gói """
    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """
    used_sessions: int | None | Unset = UNSET
    """ Số buổi đã dùng """
    total_sessions: int | None | Unset = UNSET
    """ Tổng số buổi """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    base_end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc gốc """





    def to_dict(self) -> dict[str, Any]:
        total_value = self.total_value

        debt = self.debt

        package_name: None | str | Unset
        if isinstance(self.package_name, Unset):
            package_name = UNSET
        else:
            package_name = self.package_name

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        used_sessions: int | None | Unset
        if isinstance(self.used_sessions, Unset):
            used_sessions = UNSET
        else:
            used_sessions = self.used_sessions

        total_sessions: int | None | Unset
        if isinstance(self.total_sessions, Unset):
            total_sessions = UNSET
        else:
            total_sessions = self.total_sessions

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        base_end_date: None | str | Unset
        if isinstance(self.base_end_date, Unset):
            base_end_date = UNSET
        elif isinstance(self.base_end_date, datetime.date):
            base_end_date = self.base_end_date.isoformat()
        else:
            base_end_date = self.base_end_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "totalValue": total_value,
            "debt": debt,
        })
        if package_name is not UNSET:
            field_dict["packageName"] = package_name
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if used_sessions is not UNSET:
            field_dict["usedSessions"] = used_sessions
        if total_sessions is not UNSET:
            field_dict["totalSessions"] = total_sessions
        if status is not UNSET:
            field_dict["status"] = status
        if base_end_date is not UNSET:
            field_dict["baseEndDate"] = base_end_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total_value = d.pop("totalValue")

        debt = d.pop("debt")

        def _parse_package_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package_name = _parse_package_name(d.pop("packageName", UNSET))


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


        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)



                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))


        def _parse_used_sessions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        used_sessions = _parse_used_sessions(d.pop("usedSessions", UNSET))


        def _parse_total_sessions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_sessions = _parse_total_sessions(d.pop("totalSessions", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_base_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                base_end_date_type_0 = datetime.date.fromisoformat(data)



                return base_end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        base_end_date = _parse_base_end_date(d.pop("baseEndDate", UNSET))


        activity_impact_snapshot_dto = cls(
            total_value=total_value,
            debt=debt,
            package_name=package_name,
            start_date=start_date,
            end_date=end_date,
            used_sessions=used_sessions,
            total_sessions=total_sessions,
            status=status,
            base_end_date=base_end_date,
        )

        return activity_impact_snapshot_dto

