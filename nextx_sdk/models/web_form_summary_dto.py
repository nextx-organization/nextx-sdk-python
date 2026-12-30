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






T = TypeVar("T", bound="WebFormSummaryDto")



@_attrs_define
class WebFormSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    form_type: None | str | Unset = UNSET
    """ Loại biểu mẫu """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    views_count: int | Unset = UNSET
    """ Số lượt xem """
    submit_count: int | Unset = UNSET
    """ Số lượt gửi """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    archived_at: datetime.datetime | None | Unset = UNSET
    """ Lưu trữ lúc """
    submit7d: int | Unset = UNSET
    """ Lượt gửi trong 7 ngày """
    failed_sync_count: int | Unset = UNSET
    """ Số lần đồng bộ lỗi """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        form_type: None | str | Unset
        if isinstance(self.form_type, Unset):
            form_type = UNSET
        else:
            form_type = self.form_type

        is_active = self.is_active

        views_count = self.views_count

        submit_count = self.submit_count

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        archived_at: None | str | Unset
        if isinstance(self.archived_at, Unset):
            archived_at = UNSET
        elif isinstance(self.archived_at, datetime.datetime):
            archived_at = self.archived_at.isoformat()
        else:
            archived_at = self.archived_at

        submit7d = self.submit7d

        failed_sync_count = self.failed_sync_count


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if form_type is not UNSET:
            field_dict["formType"] = form_type
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if views_count is not UNSET:
            field_dict["viewsCount"] = views_count
        if submit_count is not UNSET:
            field_dict["submitCount"] = submit_count
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if status is not UNSET:
            field_dict["status"] = status
        if archived_at is not UNSET:
            field_dict["archivedAt"] = archived_at
        if submit7d is not UNSET:
            field_dict["submit7d"] = submit7d
        if failed_sync_count is not UNSET:
            field_dict["failedSyncCount"] = failed_sync_count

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




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_form_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        form_type = _parse_form_type(d.pop("formType", UNSET))


        is_active = d.pop("isActive", UNSET)

        views_count = d.pop("viewsCount", UNSET)

        submit_count = d.pop("submitCount", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_archived_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                archived_at_type_0 = datetime.datetime.fromisoformat(data)



                return archived_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        archived_at = _parse_archived_at(d.pop("archivedAt", UNSET))


        submit7d = d.pop("submit7d", UNSET)

        failed_sync_count = d.pop("failedSyncCount", UNSET)

        web_form_summary_dto = cls(
            id=id,
            name=name,
            form_type=form_type,
            is_active=is_active,
            views_count=views_count,
            submit_count=submit_count,
            created_at=created_at,
            status=status,
            archived_at=archived_at,
            submit7d=submit7d,
            failed_sync_count=failed_sync_count,
        )

        return web_form_summary_dto

