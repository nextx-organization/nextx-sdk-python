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
  from ..models.dimension_value_dto import DimensionValueDto





T = TypeVar("T", bound="DimensionDto")



@_attrs_define
class DimensionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    legal_entity_id: UUID | Unset = UNSET
    """ Id pháp nhân """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    values: list[DimensionValueDto] | None | Unset = UNSET
    """ Các giá trị """





    def to_dict(self) -> dict[str, Any]:
        from ..models.dimension_value_dto import DimensionValueDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        legal_entity_id: str | Unset = UNSET
        if not isinstance(self.legal_entity_id, Unset):
            legal_entity_id = str(self.legal_entity_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        is_active = self.is_active

        values: list[dict[str, Any]] | None | Unset
        if isinstance(self.values, Unset):
            values = UNSET
        elif isinstance(self.values, list):
            values = []
            for values_type_0_item_data in self.values:
                values_type_0_item = values_type_0_item_data.to_dict()
                values.append(values_type_0_item)


        else:
            values = self.values


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if legal_entity_id is not UNSET:
            field_dict["legalEntityId"] = legal_entity_id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dimension_value_dto import DimensionValueDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _legal_entity_id = d.pop("legalEntityId", UNSET)
        legal_entity_id: UUID | Unset
        if isinstance(_legal_entity_id,  Unset):
            legal_entity_id = UNSET
        else:
            legal_entity_id = UUID(_legal_entity_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        is_active = d.pop("isActive", UNSET)

        def _parse_values(data: object) -> list[DimensionValueDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                values_type_0 = []
                _values_type_0 = data
                for values_type_0_item_data in (_values_type_0):
                    values_type_0_item = DimensionValueDto.from_dict(values_type_0_item_data)



                    values_type_0.append(values_type_0_item)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[DimensionValueDto] | None | Unset, data)

        values = _parse_values(d.pop("values", UNSET))


        dimension_dto = cls(
            id=id,
            legal_entity_id=legal_entity_id,
            code=code,
            name=name,
            is_active=is_active,
            values=values,
        )

        return dimension_dto

