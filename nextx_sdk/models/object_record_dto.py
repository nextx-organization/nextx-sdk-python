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

if TYPE_CHECKING:
  from ..models.object_link_dto import ObjectLinkDto





T = TypeVar("T", bound="ObjectRecordDto")



@_attrs_define
class ObjectRecordDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    type_key: None | str | Unset = UNSET
    """ Mã loại đối tượng """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    values: Any | Unset = UNSET
    """ Các giá trị """
    links: list[ObjectLinkDto] | None | Unset = UNSET
    """ Các liên kết """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    written_by_app: None | str | Unset = UNSET
    """ Ứng dụng đã ghi bản ghi này """





    def to_dict(self) -> dict[str, Any]:
        from ..models.object_link_dto import ObjectLinkDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        type_key: None | str | Unset
        if isinstance(self.type_key, Unset):
            type_key = UNSET
        else:
            type_key = self.type_key

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        values = self.values

        links: list[dict[str, Any]] | None | Unset
        if isinstance(self.links, Unset):
            links = UNSET
        elif isinstance(self.links, list):
            links = []
            for links_type_0_item_data in self.links:
                links_type_0_item = links_type_0_item_data.to_dict()
                links.append(links_type_0_item)


        else:
            links = self.links

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        written_by_app: None | str | Unset
        if isinstance(self.written_by_app, Unset):
            written_by_app = UNSET
        else:
            written_by_app = self.written_by_app


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if type_key is not UNSET:
            field_dict["typeKey"] = type_key
        if title is not UNSET:
            field_dict["title"] = title
        if values is not UNSET:
            field_dict["values"] = values
        if links is not UNSET:
            field_dict["links"] = links
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if written_by_app is not UNSET:
            field_dict["writtenByApp"] = written_by_app

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_link_dto import ObjectLinkDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_type_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_key = _parse_type_key(d.pop("typeKey", UNSET))


        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))


        values = d.pop("values", UNSET)

        def _parse_links(data: object) -> list[ObjectLinkDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                links_type_0 = []
                _links_type_0 = data
                for links_type_0_item_data in (_links_type_0):
                    links_type_0_item = ObjectLinkDto.from_dict(links_type_0_item_data)



                    links_type_0.append(links_type_0_item)

                return links_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ObjectLinkDto] | None | Unset, data)

        links = _parse_links(d.pop("links", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        def _parse_written_by_app(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        written_by_app = _parse_written_by_app(d.pop("writtenByApp", UNSET))


        object_record_dto = cls(
            id=id,
            type_key=type_key,
            title=title,
            values=values,
            links=links,
            created_at=created_at,
            updated_at=updated_at,
            written_by_app=written_by_app,
        )

        return object_record_dto

