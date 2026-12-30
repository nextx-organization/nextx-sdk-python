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
  from ..models.attribute_definition_dto_name_type_0 import AttributeDefinitionDtoNameType0
  from ..models.attribute_option_dto import AttributeOptionDto





T = TypeVar("T", bound="AttributeDefinitionDto")



@_attrs_define
class AttributeDefinitionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: AttributeDefinitionDtoNameType0 | None | Unset = UNSET
    """ Tên """
    code: None | str | Unset = UNSET
    """ Mã """
    input_type: None | str | Unset = UNSET
    """ Kiểu nhập: `TEXT`, `NUMBER`, `SELECT`, `MULTISELECT` """
    options: list[AttributeOptionDto] | None | Unset = UNSET
    """ Các lựa chọn """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    is_filterable: bool | Unset = UNSET
    """ Có dùng để lọc sản phẩm không """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """





    def to_dict(self) -> dict[str, Any]:
        from ..models.attribute_definition_dto_name_type_0 import AttributeDefinitionDtoNameType0 # noqa: PLC0415
        from ..models.attribute_option_dto import AttributeOptionDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: dict[str, Any] | None | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        elif isinstance(self.name, AttributeDefinitionDtoNameType0):
            name = self.name.to_dict()
        else:
            name = self.name

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        input_type: None | str | Unset
        if isinstance(self.input_type, Unset):
            input_type = UNSET
        else:
            input_type = self.input_type

        options: list[dict[str, Any]] | None | Unset
        if isinstance(self.options, Unset):
            options = UNSET
        elif isinstance(self.options, list):
            options = []
            for options_type_0_item_data in self.options:
                options_type_0_item = options_type_0_item_data.to_dict()
                options.append(options_type_0_item)


        else:
            options = self.options

        is_active = self.is_active

        is_filterable = self.is_filterable

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if code is not UNSET:
            field_dict["code"] = code
        if input_type is not UNSET:
            field_dict["inputType"] = input_type
        if options is not UNSET:
            field_dict["options"] = options
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if is_filterable is not UNSET:
            field_dict["isFilterable"] = is_filterable
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attribute_definition_dto_name_type_0 import AttributeDefinitionDtoNameType0 # noqa: PLC0415
        from ..models.attribute_option_dto import AttributeOptionDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> AttributeDefinitionDtoNameType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                name_type_0 = AttributeDefinitionDtoNameType0.from_dict(data)



                return name_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AttributeDefinitionDtoNameType0 | None | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_input_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        input_type = _parse_input_type(d.pop("inputType", UNSET))


        def _parse_options(data: object) -> list[AttributeOptionDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                options_type_0 = []
                _options_type_0 = data
                for options_type_0_item_data in (_options_type_0):
                    options_type_0_item = AttributeOptionDto.from_dict(options_type_0_item_data)



                    options_type_0.append(options_type_0_item)

                return options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AttributeOptionDto] | None | Unset, data)

        options = _parse_options(d.pop("options", UNSET))


        is_active = d.pop("isActive", UNSET)

        is_filterable = d.pop("isFilterable", UNSET)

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




        attribute_definition_dto = cls(
            id=id,
            name=name,
            code=code,
            input_type=input_type,
            options=options,
            is_active=is_active,
            is_filterable=is_filterable,
            created_at=created_at,
            updated_at=updated_at,
        )

        return attribute_definition_dto

