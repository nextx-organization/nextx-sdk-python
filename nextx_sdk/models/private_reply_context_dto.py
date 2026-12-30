from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PrivateReplyContextDto")



@_attrs_define
class PrivateReplyContextDto:
    

    comment_id: None | str | Unset = UNSET
    """ Id bình luận """
    comment_snippet: None | str | Unset = UNSET
    """ Trích bình luận """
    post_id: None | str | Unset = UNSET
    """ Id bài viết """
    post_title: None | str | Unset = UNSET
    """ Tiêu đề bài viết """





    def to_dict(self) -> dict[str, Any]:
        comment_id: None | str | Unset
        if isinstance(self.comment_id, Unset):
            comment_id = UNSET
        else:
            comment_id = self.comment_id

        comment_snippet: None | str | Unset
        if isinstance(self.comment_snippet, Unset):
            comment_snippet = UNSET
        else:
            comment_snippet = self.comment_snippet

        post_id: None | str | Unset
        if isinstance(self.post_id, Unset):
            post_id = UNSET
        else:
            post_id = self.post_id

        post_title: None | str | Unset
        if isinstance(self.post_title, Unset):
            post_title = UNSET
        else:
            post_title = self.post_title


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if comment_id is not UNSET:
            field_dict["commentId"] = comment_id
        if comment_snippet is not UNSET:
            field_dict["commentSnippet"] = comment_snippet
        if post_id is not UNSET:
            field_dict["postId"] = post_id
        if post_title is not UNSET:
            field_dict["postTitle"] = post_title

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_comment_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment_id = _parse_comment_id(d.pop("commentId", UNSET))


        def _parse_comment_snippet(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment_snippet = _parse_comment_snippet(d.pop("commentSnippet", UNSET))


        def _parse_post_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        post_id = _parse_post_id(d.pop("postId", UNSET))


        def _parse_post_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        post_title = _parse_post_title(d.pop("postTitle", UNSET))


        private_reply_context_dto = cls(
            comment_id=comment_id,
            comment_snippet=comment_snippet,
            post_id=post_id,
            post_title=post_title,
        )

        return private_reply_context_dto

