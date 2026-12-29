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






T = TypeVar("T", bound="IntegrationCheckinContractDto")



@_attrs_define
class IntegrationCheckinContractDto:
    

    id: UUID
    """ Id bản ghi """
    contract_code: None | str
    """ Mã hợp đồng """
    package_name: None | str
    """ Tên gói """
    status: None | str
    """ Trạng thái """
    used_sessions: int
    """ Số buổi đã dùng """
    session_deducted: bool
    """ Đã trừ buổi """
    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    expire_date: datetime.date | None | Unset = UNSET
    """ Ngày hết hạn """
    total_sessions: int | None | Unset = UNSET
    """ Tổng số buổi """
    remaining_sessions: int | None | Unset = UNSET
    """ Số buổi còn lại """
    remaining_days: int | None | Unset = UNSET
    """ Số ngày còn lại """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        contract_code: None | str
        contract_code = self.contract_code

        package_name: None | str
        package_name = self.package_name

        status: None | str
        status = self.status

        used_sessions = self.used_sessions

        session_deducted = self.session_deducted

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        expire_date: None | str | Unset
        if isinstance(self.expire_date, Unset):
            expire_date = UNSET
        elif isinstance(self.expire_date, datetime.date):
            expire_date = self.expire_date.isoformat()
        else:
            expire_date = self.expire_date

        total_sessions: int | None | Unset
        if isinstance(self.total_sessions, Unset):
            total_sessions = UNSET
        else:
            total_sessions = self.total_sessions

        remaining_sessions: int | None | Unset
        if isinstance(self.remaining_sessions, Unset):
            remaining_sessions = UNSET
        else:
            remaining_sessions = self.remaining_sessions

        remaining_days: int | None | Unset
        if isinstance(self.remaining_days, Unset):
            remaining_days = UNSET
        else:
            remaining_days = self.remaining_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "contractCode": contract_code,
            "packageName": package_name,
            "status": status,
            "usedSessions": used_sessions,
            "sessionDeducted": session_deducted,
        })
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if expire_date is not UNSET:
            field_dict["expireDate"] = expire_date
        if total_sessions is not UNSET:
            field_dict["totalSessions"] = total_sessions
        if remaining_sessions is not UNSET:
            field_dict["remainingSessions"] = remaining_sessions
        if remaining_days is not UNSET:
            field_dict["remainingDays"] = remaining_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_contract_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        contract_code = _parse_contract_code(d.pop("contractCode"))


        def _parse_package_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_name = _parse_package_name(d.pop("packageName"))


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        used_sessions = d.pop("usedSessions")

        session_deducted = d.pop("sessionDeducted")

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


        def _parse_expire_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expire_date_type_0 = datetime.date.fromisoformat(data)



                return expire_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expire_date = _parse_expire_date(d.pop("expireDate", UNSET))


        def _parse_total_sessions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_sessions = _parse_total_sessions(d.pop("totalSessions", UNSET))


        def _parse_remaining_sessions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        remaining_sessions = _parse_remaining_sessions(d.pop("remainingSessions", UNSET))


        def _parse_remaining_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        remaining_days = _parse_remaining_days(d.pop("remainingDays", UNSET))


        integration_checkin_contract_dto = cls(
            id=id,
            contract_code=contract_code,
            package_name=package_name,
            status=status,
            used_sessions=used_sessions,
            session_deducted=session_deducted,
            start_date=start_date,
            expire_date=expire_date,
            total_sessions=total_sessions,
            remaining_sessions=remaining_sessions,
            remaining_days=remaining_days,
        )

        return integration_checkin_contract_dto

