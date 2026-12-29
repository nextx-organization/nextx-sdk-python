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






T = TypeVar("T", bound="EmailTemplateDto")



@_attrs_define
class EmailTemplateDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    description: None | str | Unset = UNSET
    """ Mô tả """
    category: None | str | Unset = UNSET
    """ Nhóm phân loại """
    mjml_url: None | str | Unset = UNSET
    """ Đường dẫn bản MJML """
    html_url: None | str | Unset = UNSET
    """ Đường dẫn bản HTML """
    thumbnail_url: None | str | Unset = UNSET
    """ Ảnh thu nhỏ """
    variables: list[str] | None | Unset = UNSET
    """ Các biến trong mẫu """
    is_system: bool | Unset = UNSET
    """ Có sẵn của hệ thống """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    design_json: None | str | Unset = UNSET
    """ Thiết kế email dạng JSON """
    mjml_content: None | str | Unset = UNSET
    """ Mã nguồn MJML của email """
    editor_mode: None | str | Unset = UNSET
    """ Kiểu soạn email: `visual` kéo thả, `mjml` viết mã """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        mjml_url: None | str | Unset
        if isinstance(self.mjml_url, Unset):
            mjml_url = UNSET
        else:
            mjml_url = self.mjml_url

        html_url: None | str | Unset
        if isinstance(self.html_url, Unset):
            html_url = UNSET
        else:
            html_url = self.html_url

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
            thumbnail_url = self.thumbnail_url

        variables: list[str] | None | Unset
        if isinstance(self.variables, Unset):
            variables = UNSET
        elif isinstance(self.variables, list):
            variables = self.variables


        else:
            variables = self.variables

        is_system = self.is_system

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        design_json: None | str | Unset
        if isinstance(self.design_json, Unset):
            design_json = UNSET
        else:
            design_json = self.design_json

        mjml_content: None | str | Unset
        if isinstance(self.mjml_content, Unset):
            mjml_content = UNSET
        else:
            mjml_content = self.mjml_content

        editor_mode: None | str | Unset
        if isinstance(self.editor_mode, Unset):
            editor_mode = UNSET
        else:
            editor_mode = self.editor_mode


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if category is not UNSET:
            field_dict["category"] = category
        if mjml_url is not UNSET:
            field_dict["mjmlUrl"] = mjml_url
        if html_url is not UNSET:
            field_dict["htmlUrl"] = html_url
        if thumbnail_url is not UNSET:
            field_dict["thumbnailUrl"] = thumbnail_url
        if variables is not UNSET:
            field_dict["variables"] = variables
        if is_system is not UNSET:
            field_dict["isSystem"] = is_system
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if design_json is not UNSET:
            field_dict["designJson"] = design_json
        if mjml_content is not UNSET:
            field_dict["mjmlContent"] = mjml_content
        if editor_mode is not UNSET:
            field_dict["editorMode"] = editor_mode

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


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        def _parse_mjml_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mjml_url = _parse_mjml_url(d.pop("mjmlUrl", UNSET))


        def _parse_html_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        html_url = _parse_html_url(d.pop("htmlUrl", UNSET))


        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnailUrl", UNSET))


        def _parse_variables(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                variables_type_0 = cast(list[str], data)

                return variables_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        variables = _parse_variables(d.pop("variables", UNSET))


        is_system = d.pop("isSystem", UNSET)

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




        def _parse_design_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        design_json = _parse_design_json(d.pop("designJson", UNSET))


        def _parse_mjml_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mjml_content = _parse_mjml_content(d.pop("mjmlContent", UNSET))


        def _parse_editor_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        editor_mode = _parse_editor_mode(d.pop("editorMode", UNSET))


        email_template_dto = cls(
            id=id,
            name=name,
            description=description,
            category=category,
            mjml_url=mjml_url,
            html_url=html_url,
            thumbnail_url=thumbnail_url,
            variables=variables,
            is_system=is_system,
            created_at=created_at,
            updated_at=updated_at,
            design_json=design_json,
            mjml_content=mjml_content,
            editor_mode=editor_mode,
        )

        return email_template_dto

