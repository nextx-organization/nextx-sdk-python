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






T = TypeVar("T", bound="PtSessionMemberDto")



@_attrs_define
class PtSessionMemberDto:
    

    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    member_code: None | str
    """ Mã hội viên """
    member_name: None | str
    """ Tên hội viên """
    subscription_id: UUID
    """ Id gói đã đăng ký """
    attendance_status: None | str
    """ Trạng thái điểm danh """
    contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng """
    package_name: None | str | Unset = UNSET
    """ Tên gói """
    unopened_scan_at: datetime.datetime | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        gym_profile_id = str(self.gym_profile_id)

        member_code: None | str
        member_code = self.member_code

        member_name: None | str
        member_name = self.member_name

        subscription_id = str(self.subscription_id)

        attendance_status: None | str
        attendance_status = self.attendance_status

        contract_code: None | str | Unset
        if isinstance(self.contract_code, Unset):
            contract_code = UNSET
        else:
            contract_code = self.contract_code

        package_name: None | str | Unset
        if isinstance(self.package_name, Unset):
            package_name = UNSET
        else:
            package_name = self.package_name

        unopened_scan_at: None | str | Unset
        if isinstance(self.unopened_scan_at, Unset):
            unopened_scan_at = UNSET
        elif isinstance(self.unopened_scan_at, datetime.datetime):
            unopened_scan_at = self.unopened_scan_at.isoformat()
        else:
            unopened_scan_at = self.unopened_scan_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "gymProfileId": gym_profile_id,
            "memberCode": member_code,
            "memberName": member_name,
            "subscriptionId": subscription_id,
            "attendanceStatus": attendance_status,
        })
        if contract_code is not UNSET:
            field_dict["contractCode"] = contract_code
        if package_name is not UNSET:
            field_dict["packageName"] = package_name
        if unopened_scan_at is not UNSET:
            field_dict["unopenedScanAt"] = unopened_scan_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gym_profile_id = UUID(d.pop("gymProfileId"))




        def _parse_member_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_code = _parse_member_code(d.pop("memberCode"))


        def _parse_member_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_name = _parse_member_name(d.pop("memberName"))


        subscription_id = UUID(d.pop("subscriptionId"))




        def _parse_attendance_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        attendance_status = _parse_attendance_status(d.pop("attendanceStatus"))


        def _parse_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_code = _parse_contract_code(d.pop("contractCode", UNSET))


        def _parse_package_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        package_name = _parse_package_name(d.pop("packageName", UNSET))


        def _parse_unopened_scan_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                unopened_scan_at_type_0 = datetime.datetime.fromisoformat(data)



                return unopened_scan_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        unopened_scan_at = _parse_unopened_scan_at(d.pop("unopenedScanAt", UNSET))


        pt_session_member_dto = cls(
            gym_profile_id=gym_profile_id,
            member_code=member_code,
            member_name=member_name,
            subscription_id=subscription_id,
            attendance_status=attendance_status,
            contract_code=contract_code,
            package_name=package_name,
            unopened_scan_at=unopened_scan_at,
        )

        return pt_session_member_dto

