from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.custom_field_definition_dto import CustomFieldDefinitionDto





T = TypeVar("T", bound="MemberCustomFieldsDto")



@_attrs_define
class MemberCustomFieldsDto:
    

    member_id: UUID
    """ Id hội viên """
    values: Any
    """ Các giá trị """
    fields: list[CustomFieldDefinitionDto] | None
    """ Các trường """





    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_field_definition_dto import CustomFieldDefinitionDto # noqa: PLC0415
        member_id = str(self.member_id)

        values = self.values

        fields: list[dict[str, Any]] | None
        if isinstance(self.fields, list):
            fields = []
            for fields_type_0_item_data in self.fields:
                fields_type_0_item = fields_type_0_item_data.to_dict()
                fields.append(fields_type_0_item)


        else:
            fields = self.fields


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "memberId": member_id,
            "values": values,
            "fields": fields,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.custom_field_definition_dto import CustomFieldDefinitionDto # noqa: PLC0415
        d = dict(src_dict)
        member_id = UUID(d.pop("memberId"))




        values = d.pop("values")

        def _parse_fields(data: object) -> list[CustomFieldDefinitionDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                fields_type_0 = []
                _fields_type_0 = data
                for fields_type_0_item_data in (_fields_type_0):
                    fields_type_0_item = CustomFieldDefinitionDto.from_dict(fields_type_0_item_data)



                    fields_type_0.append(fields_type_0_item)

                return fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CustomFieldDefinitionDto] | None, data)

        fields = _parse_fields(d.pop("fields"))


        member_custom_fields_dto = cls(
            member_id=member_id,
            values=values,
            fields=fields,
        )

        return member_custom_fields_dto

