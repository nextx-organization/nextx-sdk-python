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






T = TypeVar("T", bound="IntegrationContractDto")



@_attrs_define
class IntegrationContractDto:
    

    id: UUID
    """ Id bản ghi """
    contract_code: None | str
    """ Mã hợp đồng """
    member_id: UUID
    """ Id hội viên """
    package_id: UUID
    """ Id gói """
    package_name: None | str
    """ Tên gói """
    package_type: None | str
    """ Loại gói: `STANDARD` tập thường, `PT` huấn luyện viên, `CLASS` lớp """
    status: None | str
    """ Trạng thái """
    used_sessions: int
    """ Số buổi đã dùng """
    branch_id: UUID
    """ Id chi nhánh """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    updated_at: datetime.datetime
    """ Thời điểm cập nhật gần nhất """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    expire_date: datetime.date | None | Unset = UNSET
    """ Ngày hết hạn """
    total_sessions: int | None | Unset = UNSET
    """ Tổng số buổi """
    branch_code: None | str | Unset = UNSET
    """ Mã chi nhánh """
    contract_date: datetime.date | None | Unset = UNSET
    """ Ngày ký hợp đồng """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        contract_code: None | str
        contract_code = self.contract_code

        member_id = str(self.member_id)

        package_id = str(self.package_id)

        package_name: None | str
        package_name = self.package_name

        package_type: None | str
        package_type = self.package_type

        status: None | str
        status = self.status

        used_sessions = self.used_sessions

        branch_id = str(self.branch_id)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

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

        branch_code: None | str | Unset
        if isinstance(self.branch_code, Unset):
            branch_code = UNSET
        else:
            branch_code = self.branch_code

        contract_date: None | str | Unset
        if isinstance(self.contract_date, Unset):
            contract_date = UNSET
        elif isinstance(self.contract_date, datetime.date):
            contract_date = self.contract_date.isoformat()
        else:
            contract_date = self.contract_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "contractCode": contract_code,
            "memberId": member_id,
            "packageId": package_id,
            "packageName": package_name,
            "packageType": package_type,
            "status": status,
            "usedSessions": used_sessions,
            "branchId": branch_id,
            "createdAt": created_at,
            "updatedAt": updated_at,
        })
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if expire_date is not UNSET:
            field_dict["expireDate"] = expire_date
        if total_sessions is not UNSET:
            field_dict["totalSessions"] = total_sessions
        if branch_code is not UNSET:
            field_dict["branchCode"] = branch_code
        if contract_date is not UNSET:
            field_dict["contractDate"] = contract_date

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


        member_id = UUID(d.pop("memberId"))




        package_id = UUID(d.pop("packageId"))




        def _parse_package_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_name = _parse_package_name(d.pop("packageName"))


        def _parse_package_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_type = _parse_package_type(d.pop("packageType"))


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        used_sessions = d.pop("usedSessions")

        branch_id = UUID(d.pop("branchId"))




        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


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


        def _parse_branch_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_code = _parse_branch_code(d.pop("branchCode", UNSET))


        def _parse_contract_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_date_type_0 = datetime.date.fromisoformat(data)



                return contract_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        contract_date = _parse_contract_date(d.pop("contractDate", UNSET))


        integration_contract_dto = cls(
            id=id,
            contract_code=contract_code,
            member_id=member_id,
            package_id=package_id,
            package_name=package_name,
            package_type=package_type,
            status=status,
            used_sessions=used_sessions,
            branch_id=branch_id,
            created_at=created_at,
            updated_at=updated_at,
            member_code=member_code,
            start_date=start_date,
            expire_date=expire_date,
            total_sessions=total_sessions,
            branch_code=branch_code,
            contract_date=contract_date,
        )

        return integration_contract_dto

