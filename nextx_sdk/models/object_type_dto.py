from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.object_field_dto import ObjectFieldDto





T = TypeVar("T", bound="ObjectTypeDto")



@_attrs_define
class ObjectTypeDto:
    

    id: None | Unset | UUID = UNSET
    """ Id bản ghi """
    key: None | str | Unset = UNSET
    """ Mã """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    icon: None | str | Unset = UNSET
    """ Biểu tượng """
    fields: list[ObjectFieldDto] | None | Unset = UNSET
    """ Các trường """
    primary_field_key: None | str | Unset = UNSET
    """ Mã trường chính """
    associations: list[str] | None | Unset = UNSET
    """ Các liên kết với đối tượng khác """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    active: bool | Unset = UNSET
    """ Số đang hoạt động """
    source: None | str | Unset = UNSET
    """ Nguồn """
    app_key: None | str | Unset = UNSET
    """ Mã ứng dụng """
    app_name: None | str | Unset = UNSET
    """ Tên ứng dụng """
    client_id: None | str | Unset = UNSET
    """ Mã ứng dụng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.object_field_dto import ObjectFieldDto # noqa: PLC0415
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        elif isinstance(self.id, UUID):
            id = str(self.id)
        else:
            id = self.id

        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        icon: None | str | Unset
        if isinstance(self.icon, Unset):
            icon = UNSET
        else:
            icon = self.icon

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

        primary_field_key: None | str | Unset
        if isinstance(self.primary_field_key, Unset):
            primary_field_key = UNSET
        else:
            primary_field_key = self.primary_field_key

        associations: list[str] | None | Unset
        if isinstance(self.associations, Unset):
            associations = UNSET
        elif isinstance(self.associations, list):
            associations = self.associations


        else:
            associations = self.associations

        sort_order = self.sort_order

        active = self.active

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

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

        client_id: None | str | Unset
        if isinstance(self.client_id, Unset):
            client_id = UNSET
        else:
            client_id = self.client_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if key is not UNSET:
            field_dict["key"] = key
        if label is not UNSET:
            field_dict["label"] = label
        if icon is not UNSET:
            field_dict["icon"] = icon
        if fields is not UNSET:
            field_dict["fields"] = fields
        if primary_field_key is not UNSET:
            field_dict["primaryFieldKey"] = primary_field_key
        if associations is not UNSET:
            field_dict["associations"] = associations
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if active is not UNSET:
            field_dict["active"] = active
        if source is not UNSET:
            field_dict["source"] = source
        if app_key is not UNSET:
            field_dict["appKey"] = app_key
        if app_name is not UNSET:
            field_dict["appName"] = app_name
        if client_id is not UNSET:
            field_dict["clientId"] = client_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.object_field_dto import ObjectFieldDto # noqa: PLC0415
        d = dict(src_dict)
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


        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        def _parse_icon(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        icon = _parse_icon(d.pop("icon", UNSET))


        def _parse_fields(data: object) -> list[ObjectFieldDto] | None | Unset:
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
                    fields_type_0_item = ObjectFieldDto.from_dict(fields_type_0_item_data)



                    fields_type_0.append(fields_type_0_item)

                return fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ObjectFieldDto] | None | Unset, data)

        fields = _parse_fields(d.pop("fields", UNSET))


        def _parse_primary_field_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_field_key = _parse_primary_field_key(d.pop("primaryFieldKey", UNSET))


        def _parse_associations(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                associations_type_0 = cast(list[str], data)

                return associations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        associations = _parse_associations(d.pop("associations", UNSET))


        sort_order = d.pop("sortOrder", UNSET)

        active = d.pop("active", UNSET)

        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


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


        def _parse_client_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        client_id = _parse_client_id(d.pop("clientId", UNSET))


        object_type_dto = cls(
            id=id,
            key=key,
            label=label,
            icon=icon,
            fields=fields,
            primary_field_key=primary_field_key,
            associations=associations,
            sort_order=sort_order,
            active=active,
            source=source,
            app_key=app_key,
            app_name=app_name,
            client_id=client_id,
        )

        return object_type_dto

