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
  from ..models.form_field_dto import FormFieldDto
  from ..models.submit_action_dto import SubmitActionDto





T = TypeVar("T", bound="WebFormDto")



@_attrs_define
class WebFormDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    form_type: None | str | Unset = UNSET
    """ Loại biểu mẫu """
    description: None | str | Unset = UNSET
    """ Mô tả """
    submit_action: SubmitActionDto | Unset = UNSET
    workflow_id: None | Unset | UUID = UNSET
    """ Id luồng tự động """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    embed_key: None | str | Unset = UNSET
    """ Mã nhúng """
    views_count: int | Unset = UNSET
    """ Số lượt xem """
    submit_count: int | Unset = UNSET
    """ Số lượt gửi """
    fields: list[FormFieldDto] | None | Unset = UNSET
    """ Các trường """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    archived_at: datetime.datetime | None | Unset = UNSET
    """ Lưu trữ lúc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.form_field_dto import FormFieldDto # noqa: PLC0415
        from ..models.submit_action_dto import SubmitActionDto # noqa: PLC0415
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

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        submit_action: dict[str, Any] | Unset = UNSET
        if not isinstance(self.submit_action, Unset):
            submit_action = self.submit_action.to_dict()

        workflow_id: None | str | Unset
        if isinstance(self.workflow_id, Unset):
            workflow_id = UNSET
        elif isinstance(self.workflow_id, UUID):
            workflow_id = str(self.workflow_id)
        else:
            workflow_id = self.workflow_id

        is_active = self.is_active

        embed_key: None | str | Unset
        if isinstance(self.embed_key, Unset):
            embed_key = UNSET
        else:
            embed_key = self.embed_key

        views_count = self.views_count

        submit_count = self.submit_count

        fields: list[dict[str, Any]] | None | Unset
        if isinstance(self.fields, Unset):
            fields = UNSET
        elif isinstance(self.fields, list):
            fields = []
            for fields_type_0_item_data in self.fields:
                fields_type_0_item = fields_type_0_item_data.to_dict()
                fields.append(fields_type_0_item)


        else:
            fields = self.fields

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if form_type is not UNSET:
            field_dict["formType"] = form_type
        if description is not UNSET:
            field_dict["description"] = description
        if submit_action is not UNSET:
            field_dict["submitAction"] = submit_action
        if workflow_id is not UNSET:
            field_dict["workflowId"] = workflow_id
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if embed_key is not UNSET:
            field_dict["embedKey"] = embed_key
        if views_count is not UNSET:
            field_dict["viewsCount"] = views_count
        if submit_count is not UNSET:
            field_dict["submitCount"] = submit_count
        if fields is not UNSET:
            field_dict["fields"] = fields
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if status is not UNSET:
            field_dict["status"] = status
        if archived_at is not UNSET:
            field_dict["archivedAt"] = archived_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.form_field_dto import FormFieldDto # noqa: PLC0415
        from ..models.submit_action_dto import SubmitActionDto # noqa: PLC0415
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


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        _submit_action = d.pop("submitAction", UNSET)
        submit_action: SubmitActionDto | Unset
        if isinstance(_submit_action,  Unset):
            submit_action = UNSET
        else:
            submit_action = SubmitActionDto.from_dict(_submit_action)




        def _parse_workflow_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                workflow_id_type_0 = UUID(data)



                return workflow_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        workflow_id = _parse_workflow_id(d.pop("workflowId", UNSET))


        is_active = d.pop("isActive", UNSET)

        def _parse_embed_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        embed_key = _parse_embed_key(d.pop("embedKey", UNSET))


        views_count = d.pop("viewsCount", UNSET)

        submit_count = d.pop("submitCount", UNSET)

        def _parse_fields(data: object) -> list[FormFieldDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fields_type_0 = []
                _fields_type_0 = data
                for fields_type_0_item_data in (_fields_type_0):
                    fields_type_0_item = FormFieldDto.from_dict(fields_type_0_item_data)



                    fields_type_0.append(fields_type_0_item)

                return fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FormFieldDto] | None | Unset, data)

        fields = _parse_fields(d.pop("fields", UNSET))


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


        web_form_dto = cls(
            id=id,
            name=name,
            form_type=form_type,
            description=description,
            submit_action=submit_action,
            workflow_id=workflow_id,
            is_active=is_active,
            embed_key=embed_key,
            views_count=views_count,
            submit_count=submit_count,
            fields=fields,
            created_at=created_at,
            updated_at=updated_at,
            status=status,
            archived_at=archived_at,
        )

        return web_form_dto

