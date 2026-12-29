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
  from ..models.directive_part_dto import DirectivePartDto
  from ..models.directive_progress_dto import DirectiveProgressDto
  from ..models.directive_source_dto import DirectiveSourceDto





T = TypeVar("T", bound="DirectiveDetailDto")



@_attrs_define
class DirectiveDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    title: None | str | Unset = UNSET
    """ Tiêu đề """
    content: None | str | Unset = UNSET
    """ Nội dung """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    due_at: datetime.datetime | None | Unset = UNSET
    """ Hạn hoàn thành """
    sent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gửi """
    cancelled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm huỷ """
    created_by: UUID | Unset = UNSET
    """ Id người tạo """
    can_manage: bool | Unset = UNSET
    """ Bạn được quản lý """
    sources: list[DirectiveSourceDto] | None | Unset = UNSET
    """ Các nguồn """
    parts: list[DirectivePartDto] | None | Unset = UNSET
    """ Các phần """
    progress: DirectiveProgressDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.directive_part_dto import DirectivePartDto # noqa: PLC0415
        from ..models.directive_progress_dto import DirectiveProgressDto # noqa: PLC0415
        from ..models.directive_source_dto import DirectiveSourceDto # noqa: PLC0415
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

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        due_at: None | str | Unset
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        cancelled_at: None | str | Unset
        if isinstance(self.cancelled_at, Unset):
            cancelled_at = UNSET
        elif isinstance(self.cancelled_at, datetime.datetime):
            cancelled_at = self.cancelled_at.isoformat()
        else:
            cancelled_at = self.cancelled_at

        created_by: str | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = str(self.created_by)

        can_manage = self.can_manage

        sources: list[dict[str, Any]] | None | Unset
        if isinstance(self.sources, Unset):
            sources = UNSET
        elif isinstance(self.sources, list):
            sources = []
            for sources_type_0_item_data in self.sources:
                sources_type_0_item = sources_type_0_item_data.to_dict()
                sources.append(sources_type_0_item)


        else:
            sources = self.sources

        parts: list[dict[str, Any]] | None | Unset
        if isinstance(self.parts, Unset):
            parts = UNSET
        elif isinstance(self.parts, list):
            parts = []
            for parts_type_0_item_data in self.parts:
                parts_type_0_item = parts_type_0_item_data.to_dict()
                parts.append(parts_type_0_item)


        else:
            parts = self.parts

        progress: dict[str, Any] | Unset = UNSET
        if not isinstance(self.progress, Unset):
            progress = self.progress.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if title is not UNSET:
            field_dict["title"] = title
        if content is not UNSET:
            field_dict["content"] = content
        if status is not UNSET:
            field_dict["status"] = status
        if due_at is not UNSET:
            field_dict["dueAt"] = due_at
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if cancelled_at is not UNSET:
            field_dict["cancelledAt"] = cancelled_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if can_manage is not UNSET:
            field_dict["canManage"] = can_manage
        if sources is not UNSET:
            field_dict["sources"] = sources
        if parts is not UNSET:
            field_dict["parts"] = parts
        if progress is not UNSET:
            field_dict["progress"] = progress

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.directive_part_dto import DirectivePartDto # noqa: PLC0415
        from ..models.directive_progress_dto import DirectiveProgressDto # noqa: PLC0415
        from ..models.directive_source_dto import DirectiveSourceDto # noqa: PLC0415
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


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_at_type_0 = datetime.datetime.fromisoformat(data)



                return due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        due_at = _parse_due_at(d.pop("dueAt", UNSET))


        def _parse_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sent_at = _parse_sent_at(d.pop("sentAt", UNSET))


        def _parse_cancelled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cancelled_at_type_0 = datetime.datetime.fromisoformat(data)



                return cancelled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        cancelled_at = _parse_cancelled_at(d.pop("cancelledAt", UNSET))


        _created_by = d.pop("createdBy", UNSET)
        created_by: UUID | Unset
        if isinstance(_created_by,  Unset):
            created_by = UNSET
        else:
            created_by = UUID(_created_by)




        can_manage = d.pop("canManage", UNSET)

        def _parse_sources(data: object) -> list[DirectiveSourceDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sources_type_0 = []
                _sources_type_0 = data
                for sources_type_0_item_data in (_sources_type_0):
                    sources_type_0_item = DirectiveSourceDto.from_dict(sources_type_0_item_data)



                    sources_type_0.append(sources_type_0_item)

                return sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DirectiveSourceDto] | None | Unset, data)

        sources = _parse_sources(d.pop("sources", UNSET))


        def _parse_parts(data: object) -> list[DirectivePartDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                parts_type_0 = []
                _parts_type_0 = data
                for parts_type_0_item_data in (_parts_type_0):
                    parts_type_0_item = DirectivePartDto.from_dict(parts_type_0_item_data)



                    parts_type_0.append(parts_type_0_item)

                return parts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DirectivePartDto] | None | Unset, data)

        parts = _parse_parts(d.pop("parts", UNSET))


        _progress = d.pop("progress", UNSET)
        progress: DirectiveProgressDto | Unset
        if isinstance(_progress,  Unset):
            progress = UNSET
        else:
            progress = DirectiveProgressDto.from_dict(_progress)




        directive_detail_dto = cls(
            id=id,
            title=title,
            content=content,
            status=status,
            due_at=due_at,
            sent_at=sent_at,
            cancelled_at=cancelled_at,
            created_by=created_by,
            can_manage=can_manage,
            sources=sources,
            parts=parts,
            progress=progress,
        )

        return directive_detail_dto

