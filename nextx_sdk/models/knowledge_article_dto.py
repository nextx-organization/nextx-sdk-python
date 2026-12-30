from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="KnowledgeArticleDto")



@_attrs_define
class KnowledgeArticleDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    content: None | str | Unset = UNSET
    """ Nội dung """
    tags: None | str | Unset = UNSET
    """ Các nhãn """
    is_published: bool | Unset = UNSET
    """ Bài đã xuất bản chưa """
    view_count: int | Unset = UNSET
    """ Số lượt xem """
    helpful_count: int | Unset = UNSET
    """ Số lượt đánh giá hữu ích """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        content: None | str | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        else:
            content = self.content

        tags: None | str | Unset
        if isinstance(self.tags, Unset):
            tags = UNSET
        else:
            tags = self.tags

        is_published = self.is_published

        view_count = self.view_count

        helpful_count = self.helpful_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if content is not UNSET:
            field_dict["content"] = content
        if tags is not UNSET:
            field_dict["tags"] = tags
        if is_published is not UNSET:
            field_dict["isPublished"] = is_published
        if view_count is not UNSET:
            field_dict["viewCount"] = view_count
        if helpful_count is not UNSET:
            field_dict["helpfulCount"] = helpful_count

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




        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


        def _parse_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content = _parse_content(d.pop("content", UNSET))


        def _parse_tags(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tags = _parse_tags(d.pop("tags", UNSET))


        is_published = d.pop("isPublished", UNSET)

        view_count = d.pop("viewCount", UNSET)

        helpful_count = d.pop("helpfulCount", UNSET)

        knowledge_article_dto = cls(
            id=id,
            title=title,
            content=content,
            tags=tags,
            is_published=is_published,
            view_count=view_count,
            helpful_count=helpful_count,
        )

        return knowledge_article_dto

