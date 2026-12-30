from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CommunityModerationPostDto")



@_attrs_define
class CommunityModerationPostDto:
    

    id: UUID
    """ Id bản ghi """
    author_gym_profile_id: UUID
    """ Id hội viên đăng bài """
    author_name: None | str
    """ Tên người viết """
    type_: None | str
    """ Loại bài: `Photo`, `Checkin`, `WorkoutActivity` """
    status: None | str
    """ Trạng thái """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    media_urls: list[str] | None
    """ Đường dẫn ảnh, video của bài """
    content: None | str | Unset = UNSET
    """ Nội dung """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        author_gym_profile_id = str(self.author_gym_profile_id)

        author_name: None | str
        author_name = self.author_name

        type_: None | str
        type_ = self.type_

        status: None | str
        status = self.status

        created_at = self.created_at.isoformat()

        media_urls: list[str] | None
        if isinstance(self.media_urls, list):
            media_urls = self.media_urls


        else:
            media_urls = self.media_urls

        content: None | str | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        else:
            content = self.content


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "authorGymProfileId": author_gym_profile_id,
            "authorName": author_name,
            "type": type_,
            "status": status,
            "createdAt": created_at,
            "mediaUrls": media_urls,
        })
        if content is not UNSET:
            field_dict["content"] = content

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        author_gym_profile_id = UUID(d.pop("authorGymProfileId"))




        def _parse_author_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        author_name = _parse_author_name(d.pop("authorName"))


        def _parse_type_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        type_ = _parse_type_(d.pop("type"))


        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        def _parse_media_urls(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                media_urls_type_0 = cast(list[str], data)

                return media_urls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        media_urls = _parse_media_urls(d.pop("mediaUrls"))


        def _parse_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content = _parse_content(d.pop("content", UNSET))


        community_moderation_post_dto = cls(
            id=id,
            author_gym_profile_id=author_gym_profile_id,
            author_name=author_name,
            type_=type_,
            status=status,
            created_at=created_at,
            media_urls=media_urls,
            content=content,
        )

        return community_moderation_post_dto

