from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="AddContactActivityRequest")



@_attrs_define
class AddContactActivityRequest:
    

    content: None | str
    """ Nội dung """
    activity_type: None | str | Unset = UNSET
    """ Loại hoạt động: `Note` hoặc `Call` """





    def to_dict(self) -> dict[str, Any]:
        content: None | str
        content = self.content

        activity_type: None | str | Unset
        if isinstance(self.activity_type, Unset):
            activity_type = UNSET
        else:
            activity_type = self.activity_type


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "content": content,
        })
        if activity_type is not UNSET:
            field_dict["activityType"] = activity_type

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_content(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        content = _parse_content(d.pop("content"))


        def _parse_activity_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        activity_type = _parse_activity_type(d.pop("activityType", UNSET))


        add_contact_activity_request = cls(
            content=content,
            activity_type=activity_type,
        )

        return add_contact_activity_request

