from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CustomFieldDefinitionDto")



@_attrs_define
class CustomFieldDefinitionDto:
    

    key: None | str
    """ Mã """
    label: None | str
    """ Nhãn hiển thị """
    kind: None | str
    """ Loại """
    options: list[str] | None
    """ Các lựa chọn """
    required: bool
    """ Bắt buộc """
    active: bool
    """ Số đang hoạt động """
    filterable: bool
    """ Dùng để lọc được """
    sort_order: int
    """ Thứ tự hiển thị """
    source: None | str
    """ Nguồn """
    id: None | Unset | UUID = UNSET
    """ Id bản ghi """
    app_key: None | str | Unset = UNSET
    """ Mã ứng dụng """
    app_name: None | str | Unset = UNSET
    """ Tên ứng dụng """





    def to_dict(self) -> dict[str, Any]:
        key: None | str
        key = self.key

        label: None | str
        label = self.label

        kind: None | str
        kind = self.kind

        options: list[str] | None
        if isinstance(self.options, list):
            options = self.options


        else:
            options = self.options

        required = self.required

        active = self.active

        filterable = self.filterable

        sort_order = self.sort_order

        source: None | str
        source = self.source

        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        app_key: None | str | Unset
        if isinstance(self.app_key, Unset):
            app_key = UNSET
        else:
            app_key = self.app_key

        app_name: None | str | Unset
        if isinstance(self.app_name, Unset):
            app_name = UNSET
        else:
            app_name = self.app_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "key": key,
            "label": label,
            "kind": kind,
            "options": options,
            "required": required,
            "active": active,
            "filterable": filterable,
            "sortOrder": sort_order,
            "source": source,
        })
        if id is not UNSET:
            field_dict["id"] = id
        if app_key is not UNSET:
            field_dict["appKey"] = app_key
        if app_name is not UNSET:
            field_dict["appName"] = app_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key = _parse_key(d.pop("key"))


        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))


        def _parse_kind(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        kind = _parse_kind(d.pop("kind"))


        def _parse_options(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                options_type_0 = cast(list[str], data)

                return options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        options = _parse_options(d.pop("options"))


        required = d.pop("required")

        active = d.pop("active")

        filterable = d.pop("filterable")

        sort_order = d.pop("sortOrder")

        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))


        def _parse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                id_type_0 = UUID(data)



                return id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        id = _parse_id(d.pop("id", UNSET))


        def _parse_app_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        app_key = _parse_app_key(d.pop("appKey", UNSET))


        def _parse_app_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        app_name = _parse_app_name(d.pop("appName", UNSET))


        custom_field_definition_dto = cls(
            key=key,
            label=label,
            kind=kind,
            options=options,
            required=required,
            active=active,
            filterable=filterable,
            sort_order=sort_order,
            source=source,
            id=id,
            app_key=app_key,
            app_name=app_name,
        )

        return custom_field_definition_dto

