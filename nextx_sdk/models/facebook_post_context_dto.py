from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="FacebookPostContextDto")



@_attrs_define
class FacebookPostContextDto:
    

    post_id: None | str | Unset = UNSET
    """ Id bài viết """
    message: None | str | Unset = UNSET
    """ Nội dung """
    permalink_url: None | str | Unset = UNSET
    """ Đường dẫn bài viết """
    full_picture: None | str | Unset = UNSET
    """ Ảnh của bài viết """





    def to_dict(self) -> dict[str, Any]:
        post_id: None | str | Unset
        if isinstance(self.post_id, Unset):
            post_id = UNSET
        else:
            post_id = self.post_id

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        permalink_url: None | str | Unset
        if isinstance(self.permalink_url, Unset):
            permalink_url = UNSET
        else:
            permalink_url = self.permalink_url

        full_picture: None | str | Unset
        if isinstance(self.full_picture, Unset):
            full_picture = UNSET
        else:
            full_picture = self.full_picture


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if post_id is not UNSET:
            field_dict["postId"] = post_id
        if message is not UNSET:
            field_dict["message"] = message
        if permalink_url is not UNSET:
            field_dict["permalinkUrl"] = permalink_url
        if full_picture is not UNSET:
            field_dict["fullPicture"] = full_picture

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_post_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        post_id = _parse_post_id(d.pop("postId", UNSET))


        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))


        def _parse_permalink_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        permalink_url = _parse_permalink_url(d.pop("permalinkUrl", UNSET))


        def _parse_full_picture(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_picture = _parse_full_picture(d.pop("fullPicture", UNSET))


        facebook_post_context_dto = cls(
            post_id=post_id,
            message=message,
            permalink_url=permalink_url,
            full_picture=full_picture,
        )

        return facebook_post_context_dto

