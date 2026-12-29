from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="TeetimeMemberDto")



@_attrs_define
class TeetimeMemberDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    membership_code: None | str | Unset = UNSET
    """ Mã thẻ hội viên """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        membership_code: None | str | Unset
        if isinstance(self.membership_code, Unset):
            membership_code = UNSET
        else:
            membership_code = self.membership_code

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if membership_code is not UNSET:
            field_dict["membershipCode"] = membership_code
        if full_name is not UNSET:
            field_dict["fullName"] = full_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_membership_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        membership_code = _parse_membership_code(d.pop("membershipCode", UNSET))


        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("fullName", UNSET))


        teetime_member_dto = cls(
            id=id,
            membership_code=membership_code,
            full_name=full_name,
        )

        return teetime_member_dto

