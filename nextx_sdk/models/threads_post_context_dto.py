from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ThreadsPostContextDto")



@_attrs_define
class ThreadsPostContextDto:
    

    post_id: None | str | Unset = UNSET
    """ Id bài viết """
    excerpt: None | str | Unset = UNSET
    """ Trích đoạn """
    permalink_url: None | str | Unset = UNSET
    """ Đường dẫn bài viết """





    def to_dict(self) -> dict[str, Any]:
        post_id: None | str | Unset
        if isinstance(self.post_id, Unset):
            post_id = UNSET
        else:
            post_id = self.post_id

        excerpt: None | str | Unset
        if isinstance(self.excerpt, Unset):
            excerpt = UNSET
        else:
            excerpt = self.excerpt

        permalink_url: None | str | Unset
        if isinstance(self.permalink_url, Unset):
            permalink_url = UNSET
        else:
            permalink_url = self.permalink_url


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if post_id is not UNSET:
            field_dict["postId"] = post_id
        if excerpt is not UNSET:
            field_dict["excerpt"] = excerpt
        if permalink_url is not UNSET:
            field_dict["permalinkUrl"] = permalink_url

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


        def _parse_excerpt(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        excerpt = _parse_excerpt(d.pop("excerpt", UNSET))


        def _parse_permalink_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        permalink_url = _parse_permalink_url(d.pop("permalinkUrl", UNSET))


        threads_post_context_dto = cls(
            post_id=post_id,
            excerpt=excerpt,
            permalink_url=permalink_url,
        )

        return threads_post_context_dto

