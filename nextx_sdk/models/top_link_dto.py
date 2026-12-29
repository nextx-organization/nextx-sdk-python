from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TopLinkDto")



@_attrs_define
class TopLinkDto:
    

    url: None | str | Unset = UNSET
    """ Đường dẫn """
    clicks: int | Unset = UNSET
    """ Lượt bấm """
    unique_contacts: int | Unset = UNSET
    """ Số người """





    def to_dict(self) -> dict[str, Any]:
        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        clicks = self.clicks

        unique_contacts = self.unique_contacts


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if url is not UNSET:
            field_dict["url"] = url
        if clicks is not UNSET:
            field_dict["clicks"] = clicks
        if unique_contacts is not UNSET:
            field_dict["uniqueContacts"] = unique_contacts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))


        clicks = d.pop("clicks", UNSET)

        unique_contacts = d.pop("uniqueContacts", UNSET)

        top_link_dto = cls(
            url=url,
            clicks=clicks,
            unique_contacts=unique_contacts,
        )

        return top_link_dto

