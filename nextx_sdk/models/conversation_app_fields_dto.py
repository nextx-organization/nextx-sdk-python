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
  from ..models.app_data_field import AppDataField
  from ..models.conversation_app_fields_dto_values_type_0 import ConversationAppFieldsDtoValuesType0





T = TypeVar("T", bound="ConversationAppFieldsDto")



@_attrs_define
class ConversationAppFieldsDto:
    

    conversation_id: UUID | Unset = UNSET
    """ Id hội thoại """
    values: ConversationAppFieldsDtoValuesType0 | None | Unset = UNSET
    """ Các giá trị """
    fields: list[AppDataField] | None | Unset = UNSET
    """ Các trường """





    def to_dict(self) -> dict[str, Any]:
        from ..models.app_data_field import AppDataField # noqa: PLC0415
        from ..models.conversation_app_fields_dto_values_type_0 import ConversationAppFieldsDtoValuesType0 # noqa: PLC0415
        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        values: dict[str, Any] | None | Unset
        if isinstance(self.values, Unset):
            values = UNSET
        elif isinstance(self.values, ConversationAppFieldsDtoValuesType0):
            values = self.values.to_dict()
        else:
            values = self.values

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if conversation_id is not UNSET:
            field_dict["conversationId"] = conversation_id
        if values is not UNSET:
            field_dict["values"] = values
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_data_field import AppDataField # noqa: PLC0415
        from ..models.conversation_app_fields_dto_values_type_0 import ConversationAppFieldsDtoValuesType0 # noqa: PLC0415
        d = dict(src_dict)
        _conversation_id = d.pop("conversationId", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id,  Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)




        def _parse_values(data: object) -> ConversationAppFieldsDtoValuesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                values_type_0 = ConversationAppFieldsDtoValuesType0.from_dict(data)



                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConversationAppFieldsDtoValuesType0 | None | Unset, data)

        values = _parse_values(d.pop("values", UNSET))


        def _parse_fields(data: object) -> list[AppDataField] | None | Unset:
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
                    fields_type_0_item = AppDataField.from_dict(fields_type_0_item_data)



                    fields_type_0.append(fields_type_0_item)

                return fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AppDataField] | None | Unset, data)

        fields = _parse_fields(d.pop("fields", UNSET))


        conversation_app_fields_dto = cls(
            conversation_id=conversation_id,
            values=values,
            fields=fields,
        )

        return conversation_app_fields_dto

