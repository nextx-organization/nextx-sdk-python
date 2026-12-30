from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CheckInCompanionDto")



@_attrs_define
class CheckInCompanionDto:
    

    companion_id: UUID
    """ Id người đi cùng """
    full_name: None | str
    """ Họ và tên """
    relationship: None | str
    """ Quan hệ """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """





    def to_dict(self) -> dict[str, Any]:
        companion_id = str(self.companion_id)

        full_name: None | str
        full_name = self.full_name

        relationship: None | str
        relationship = self.relationship

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "companionId": companion_id,
            "fullName": full_name,
            "relationship": relationship,
        })
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        companion_id = UUID(d.pop("companionId"))




        def _parse_full_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        full_name = _parse_full_name(d.pop("fullName"))


        def _parse_relationship(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        relationship = _parse_relationship(d.pop("relationship"))


        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatarUrl", UNSET))


        check_in_companion_dto = cls(
            companion_id=companion_id,
            full_name=full_name,
            relationship=relationship,
            avatar_url=avatar_url,
        )

        return check_in_companion_dto

