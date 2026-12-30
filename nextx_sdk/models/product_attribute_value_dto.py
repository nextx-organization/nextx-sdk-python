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






T = TypeVar("T", bound="ProductAttributeValueDto")



@_attrs_define
class ProductAttributeValueDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    attribute_definition_id: UUID | Unset = UNSET
    """ Id thuộc tính """
    value_text: None | str | Unset = UNSET
    """ Giá trị dạng chữ """
    value_number: float | None | Unset = UNSET
    """ Giá trị dạng số """
    value_boolean: bool | None | Unset = UNSET
    """ Giá trị dạng đúng sai """
    value_date: datetime.datetime | None | Unset = UNSET
    """ Giá trị dạng ngày """
    value_json: None | str | Unset = UNSET
    """ Giá trị dạng chuỗi JSON """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        attribute_definition_id: str | Unset = UNSET
        if not isinstance(self.attribute_definition_id, Unset):
            attribute_definition_id = str(self.attribute_definition_id)

        value_text: None | str | Unset
        if isinstance(self.value_text, Unset):
            value_text = UNSET
        else:
            value_text = self.value_text

        value_number: float | None | Unset
        if isinstance(self.value_number, Unset):
            value_number = UNSET
        else:
            value_number = self.value_number

        value_boolean: bool | None | Unset
        if isinstance(self.value_boolean, Unset):
            value_boolean = UNSET
        else:
            value_boolean = self.value_boolean

        value_date: None | str | Unset
        if isinstance(self.value_date, Unset):
            value_date = UNSET
        elif isinstance(self.value_date, datetime.datetime):
            value_date = self.value_date.isoformat()
        else:
            value_date = self.value_date

        value_json: None | str | Unset
        if isinstance(self.value_json, Unset):
            value_json = UNSET
        else:
            value_json = self.value_json


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if attribute_definition_id is not UNSET:
            field_dict["attributeDefinitionId"] = attribute_definition_id
        if value_text is not UNSET:
            field_dict["valueText"] = value_text
        if value_number is not UNSET:
            field_dict["valueNumber"] = value_number
        if value_boolean is not UNSET:
            field_dict["valueBoolean"] = value_boolean
        if value_date is not UNSET:
            field_dict["valueDate"] = value_date
        if value_json is not UNSET:
            field_dict["valueJson"] = value_json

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




        _attribute_definition_id = d.pop("attributeDefinitionId", UNSET)
        attribute_definition_id: UUID | Unset
        if isinstance(_attribute_definition_id,  Unset):
            attribute_definition_id = UNSET
        else:
            attribute_definition_id = UUID(_attribute_definition_id)




        def _parse_value_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value_text = _parse_value_text(d.pop("valueText", UNSET))


        def _parse_value_number(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        value_number = _parse_value_number(d.pop("valueNumber", UNSET))


        def _parse_value_boolean(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        value_boolean = _parse_value_boolean(d.pop("valueBoolean", UNSET))


        def _parse_value_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                value_date_type_0 = datetime.datetime.fromisoformat(data)



                return value_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        value_date = _parse_value_date(d.pop("valueDate", UNSET))


        def _parse_value_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        value_json = _parse_value_json(d.pop("valueJson", UNSET))


        product_attribute_value_dto = cls(
            id=id,
            attribute_definition_id=attribute_definition_id,
            value_text=value_text,
            value_number=value_number,
            value_boolean=value_boolean,
            value_date=value_date,
            value_json=value_json,
        )

        return product_attribute_value_dto

