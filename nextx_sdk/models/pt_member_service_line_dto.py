from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PtMemberServiceLineDto")



@_attrs_define
class PtMemberServiceLineDto:
    

    service_code: None | str
    """ Mã dịch vụ """
    sessions_used: int
    """ Số buổi đã dùng """
    session_count: int | None | Unset = UNSET
    """ Số buổi """





    def to_dict(self) -> dict[str, Any]:
        service_code: None | str
        service_code = self.service_code

        sessions_used = self.sessions_used

        session_count: int | None | Unset
        if isinstance(self.session_count, Unset):
            session_count = UNSET
        else:
            session_count = self.session_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "serviceCode": service_code,
            "sessionsUsed": sessions_used,
        })
        if session_count is not UNSET:
            field_dict["sessionCount"] = session_count

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_service_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_code = _parse_service_code(d.pop("serviceCode"))


        sessions_used = d.pop("sessionsUsed")

        def _parse_session_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        session_count = _parse_session_count(d.pop("sessionCount", UNSET))


        pt_member_service_line_dto = cls(
            service_code=service_code,
            sessions_used=sessions_used,
            session_count=session_count,
        )

        return pt_member_service_line_dto

