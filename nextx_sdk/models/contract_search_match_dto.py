from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="ContractSearchMatchDto")



@_attrs_define
class ContractSearchMatchDto:
    

    member_name: None | str
    """ Tên hội viên """
    member_code: None | str
    """ Mã hội viên """
    matched_field: None | str
    """ Khớp ở trường nào """
    is_group_member: bool
    """ Là thành viên gói nhóm """





    def to_dict(self) -> dict[str, Any]:
        member_name: None | str
        member_name = self.member_name

        member_code: None | str
        member_code = self.member_code

        matched_field: None | str
        matched_field = self.matched_field

        is_group_member = self.is_group_member


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "memberName": member_name,
            "memberCode": member_code,
            "matchedField": matched_field,
            "isGroupMember": is_group_member,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_member_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_name = _parse_member_name(d.pop("memberName"))


        def _parse_member_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        member_code = _parse_member_code(d.pop("memberCode"))


        def _parse_matched_field(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        matched_field = _parse_matched_field(d.pop("matchedField"))


        is_group_member = d.pop("isGroupMember")

        contract_search_match_dto = cls(
            member_name=member_name,
            member_code=member_code,
            matched_field=matched_field,
            is_group_member=is_group_member,
        )

        return contract_search_match_dto

