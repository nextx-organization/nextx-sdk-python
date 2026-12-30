from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="EntitlementMemberDto")



@_attrs_define
class EntitlementMemberDto:
    

    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    relation: None | str | Unset = UNSET
    """ Quan hệ với người đứng tên """
    max_sessions: int | None | Unset = UNSET
    """ Số buổi tối đa được dùng """
    used: int | Unset = UNSET
    """ Số đã dùng """





    def to_dict(self) -> dict[str, Any]:
        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        relation: None | str | Unset
        if isinstance(self.relation, Unset):
            relation = UNSET
        else:
            relation = self.relation

        max_sessions: int | None | Unset
        if isinstance(self.max_sessions, Unset):
            max_sessions = UNSET
        else:
            max_sessions = self.max_sessions

        used = self.used


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if relation is not UNSET:
            field_dict["relation"] = relation
        if max_sessions is not UNSET:
            field_dict["maxSessions"] = max_sessions
        if used is not UNSET:
            field_dict["used"] = used

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_relation(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        relation = _parse_relation(d.pop("relation", UNSET))


        def _parse_max_sessions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_sessions = _parse_max_sessions(d.pop("maxSessions", UNSET))


        used = d.pop("used", UNSET)

        entitlement_member_dto = cls(
            contact_id=contact_id,
            relation=relation,
            max_sessions=max_sessions,
            used=used,
        )

        return entitlement_member_dto

