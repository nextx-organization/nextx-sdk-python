from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TeetimeGuestDto")



@_attrs_define
class TeetimeGuestDto:
    

    member_id: None | Unset | UUID = UNSET
    """ Id hội viên """
    guest_name: None | str | Unset = UNSET
    """ Tên khách """
    is_registered_member: bool | Unset = UNSET
    """ Là hội viên """





    def to_dict(self) -> dict[str, Any]:
        member_id: None | str | Unset
        if isinstance(self.member_id, Unset):
            member_id = UNSET
        elif isinstance(self.member_id, UUID):
            member_id = str(self.member_id)
        else:
            member_id = self.member_id

        guest_name: None | str | Unset
        if isinstance(self.guest_name, Unset):
            guest_name = UNSET
        else:
            guest_name = self.guest_name

        is_registered_member = self.is_registered_member


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if member_id is not UNSET:
            field_dict["memberId"] = member_id
        if guest_name is not UNSET:
            field_dict["guestName"] = guest_name
        if is_registered_member is not UNSET:
            field_dict["isRegisteredMember"] = is_registered_member

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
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


        def _parse_guest_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        guest_name = _parse_guest_name(d.pop("guestName", UNSET))


        is_registered_member = d.pop("isRegisteredMember", UNSET)

        teetime_guest_dto = cls(
            member_id=member_id,
            guest_name=guest_name,
            is_registered_member=is_registered_member,
        )

        return teetime_guest_dto

