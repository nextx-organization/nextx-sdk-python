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






T = TypeVar("T", bound="CreateIntegrationCheckinRequest")



@_attrs_define
class CreateIntegrationCheckinRequest:
    

    external_id: None | str
    """ Id bản ghi bên hệ thống của bạn; dùng để tránh tạo trùng """
    branch_code: None | str
    """ Mã chi nhánh """
    member_id: None | Unset | UUID = UNSET
    """ Id hội viên """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    device_id: None | str | Unset = UNSET
    """ Id thiết bị """
    checked_in_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm vào """
    contract_id: None | Unset | UUID = UNSET
    """ Id hợp đồng """





    def to_dict(self) -> dict[str, Any]:
        external_id: None | str
        external_id = self.external_id

        branch_code: None | str
        branch_code = self.branch_code

        member_id: None | str | Unset
        if isinstance(self.member_id, Unset):
            member_id = UNSET
        elif isinstance(self.member_id, UUID):
            member_id = str(self.member_id)
        else:
            member_id = self.member_id

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        device_id: None | str | Unset
        if isinstance(self.device_id, Unset):
            device_id = UNSET
        else:
            device_id = self.device_id

        checked_in_at: None | str | Unset
        if isinstance(self.checked_in_at, Unset):
            checked_in_at = UNSET
        elif isinstance(self.checked_in_at, datetime.datetime):
            checked_in_at = self.checked_in_at.isoformat()
        else:
            checked_in_at = self.checked_in_at

        contract_id: None | str | Unset
        if isinstance(self.contract_id, Unset):
            contract_id = UNSET
        elif isinstance(self.contract_id, UUID):
            contract_id = str(self.contract_id)
        else:
            contract_id = self.contract_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "externalId": external_id,
            "branchCode": branch_code,
        })
        if member_id is not UNSET:
            field_dict["memberId"] = member_id
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if phone is not UNSET:
            field_dict["phone"] = phone
        if device_id is not UNSET:
            field_dict["deviceId"] = device_id
        if checked_in_at is not UNSET:
            field_dict["checkedInAt"] = checked_in_at
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_external_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        external_id = _parse_external_id(d.pop("externalId"))


        def _parse_branch_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        branch_code = _parse_branch_code(d.pop("branchCode"))


        def _parse_member_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                member_id_type_0 = UUID(data)



                return member_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        member_id = _parse_member_id(d.pop("memberId", UNSET))


        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_device_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        device_id = _parse_device_id(d.pop("deviceId", UNSET))


        def _parse_checked_in_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checked_in_at_type_0 = datetime.datetime.fromisoformat(data)



                return checked_in_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        checked_in_at = _parse_checked_in_at(d.pop("checkedInAt", UNSET))


        def _parse_contract_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                contract_id_type_0 = UUID(data)



                return contract_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        contract_id = _parse_contract_id(d.pop("contractId", UNSET))


        create_integration_checkin_request = cls(
            external_id=external_id,
            branch_code=branch_code,
            member_id=member_id,
            member_code=member_code,
            phone=phone,
            device_id=device_id,
            checked_in_at=checked_in_at,
            contract_id=contract_id,
        )

        return create_integration_checkin_request

