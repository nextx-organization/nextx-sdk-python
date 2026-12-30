from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.integration_field_dto import IntegrationFieldDto





T = TypeVar("T", bound="IntegrationSchemaDto")



@_attrs_define
class IntegrationSchemaDto:
    

    standard_fields: list[IntegrationFieldDto] | None | Unset = UNSET
    """ Các trường chuẩn """
    custom_fields: list[IntegrationFieldDto] | None | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    sources: list[str] | None | Unset = UNSET
    """ Các nguồn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.integration_field_dto import IntegrationFieldDto # noqa: PLC0415
        standard_fields: list[dict[str, Any]] | None | Unset
        if isinstance(self.standard_fields, Unset):
            standard_fields = UNSET
        elif isinstance(self.standard_fields, list):
            standard_fields = []
            for standard_fields_type_0_item_data in self.standard_fields:
                standard_fields_type_0_item = standard_fields_type_0_item_data.to_dict()
                standard_fields.append(standard_fields_type_0_item)


        else:
            standard_fields = self.standard_fields

        custom_fields: list[dict[str, Any]] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, list):
            custom_fields = []
            for custom_fields_type_0_item_data in self.custom_fields:
                custom_fields_type_0_item = custom_fields_type_0_item_data.to_dict()
                custom_fields.append(custom_fields_type_0_item)


        else:
            custom_fields = self.custom_fields

        sources: list[str] | None | Unset
        if isinstance(self.sources, Unset):
            sources = UNSET
        elif isinstance(self.sources, list):
            sources = self.sources


        else:
            sources = self.sources


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if standard_fields is not UNSET:
            field_dict["standardFields"] = standard_fields
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if sources is not UNSET:
            field_dict["sources"] = sources

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_field_dto import IntegrationFieldDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_standard_fields(data: object) -> list[IntegrationFieldDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                standard_fields_type_0 = []
                _standard_fields_type_0 = data
                for standard_fields_type_0_item_data in (_standard_fields_type_0):
                    standard_fields_type_0_item = IntegrationFieldDto.from_dict(standard_fields_type_0_item_data)



                    standard_fields_type_0.append(standard_fields_type_0_item)

                return standard_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[IntegrationFieldDto] | None | Unset, data)

        standard_fields = _parse_standard_fields(d.pop("standardFields", UNSET))


        def _parse_custom_fields(data: object) -> list[IntegrationFieldDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                custom_fields_type_0 = []
                _custom_fields_type_0 = data
                for custom_fields_type_0_item_data in (_custom_fields_type_0):
                    custom_fields_type_0_item = IntegrationFieldDto.from_dict(custom_fields_type_0_item_data)



                    custom_fields_type_0.append(custom_fields_type_0_item)

                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[IntegrationFieldDto] | None | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_sources(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sources_type_0 = cast(list[str], data)

                return sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        sources = _parse_sources(d.pop("sources", UNSET))


        integration_schema_dto = cls(
            standard_fields=standard_fields,
            custom_fields=custom_fields,
            sources=sources,
        )

        return integration_schema_dto

