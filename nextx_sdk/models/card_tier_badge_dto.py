from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CardTierBadgeDto")



@_attrs_define
class CardTierBadgeDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    code: None | str
    """ Mã """
    image_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """
    color_hex: None | str | Unset = UNSET
    """ Mã màu """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name: None | str
        name = self.name

        code: None | str
        code = self.code

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        color_hex: None | str | Unset
        if isinstance(self.color_hex, Unset):
            color_hex = UNSET
        else:
            color_hex = self.color_hex


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "code": code,
        })
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url
        if color_hex is not UNSET:
            field_dict["colorHex"] = color_hex

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code = _parse_code(d.pop("code"))


        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))


        def _parse_color_hex(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color_hex = _parse_color_hex(d.pop("colorHex", UNSET))


        card_tier_badge_dto = cls(
            id=id,
            name=name,
            code=code,
            image_url=image_url,
            color_hex=color_hex,
        )

        return card_tier_badge_dto

