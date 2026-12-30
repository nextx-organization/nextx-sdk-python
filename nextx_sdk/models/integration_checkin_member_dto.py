from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="IntegrationCheckinMemberDto")



@_attrs_define
class IntegrationCheckinMemberDto:
    

    id: UUID
    """ Id bản ghi """
    member_code: None | str
    """ Mã hội viên """
    full_name: None | str
    """ Họ và tên """
    status: None | str
    """ Trạng thái """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        member_code: None | str
        member_code = self.member_code

        full_name: None | str
        full_name = self.full_name

        status: None | str
        status = self.status


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "memberCode": member_code,
            "fullName": full_name,
            "status": status,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_member_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_code = _parse_member_code(d.pop("memberCode"))


        def _parse_full_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        full_name = _parse_full_name(d.pop("fullName"))


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        integration_checkin_member_dto = cls(
            id=id,
            member_code=member_code,
            full_name=full_name,
            status=status,
        )

        return integration_checkin_member_dto

