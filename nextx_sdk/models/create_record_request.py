from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.create_record_request_values_type_0 import CreateRecordRequestValuesType0
  from ..models.object_link_dto import ObjectLinkDto





T = TypeVar("T", bound="CreateRecordRequest")



@_attrs_define
class CreateRecordRequest:
    

    values: CreateRecordRequestValuesType0 | None
    """ Các giá trị """
    links: list[ObjectLinkDto] | None | Unset = UNSET
    """ Các liên kết. Bắt buộc khi người gọi không phải quản trị công ty. """





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_record_request_values_type_0 import CreateRecordRequestValuesType0 # noqa: PLC0415
        from ..models.object_link_dto import ObjectLinkDto # noqa: PLC0415
        values: dict[str, Any] | None
        if isinstance(self.values, CreateRecordRequestValuesType0):
            values = self.values.to_dict()
        else:
            values = self.values

        links: list[dict[str, Any]] | None | Unset
        if isinstance(self.links, Unset):
            links = UNSET
        elif isinstance(self.links, list):
            links = []
            for links_type_0_item_data in self.links:
                links_type_0_item = links_type_0_item_data.to_dict()
                links.append(links_type_0_item)


        else:
            links = self.links


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "values": values,
        })
        if links is not UNSET:
            field_dict["links"] = links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_record_request_values_type_0 import CreateRecordRequestValuesType0 # noqa: PLC0415
        from ..models.object_link_dto import ObjectLinkDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_values(data: object) -> CreateRecordRequestValuesType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                values_type_0 = CreateRecordRequestValuesType0.from_dict(data)



                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateRecordRequestValuesType0 | None, data)

        values = _parse_values(d.pop("values"))


        def _parse_links(data: object) -> list[ObjectLinkDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                links_type_0 = []
                _links_type_0 = data
                for links_type_0_item_data in (_links_type_0):
                    links_type_0_item = ObjectLinkDto.from_dict(links_type_0_item_data)



                    links_type_0.append(links_type_0_item)

                return links_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ObjectLinkDto] | None | Unset, data)

        links = _parse_links(d.pop("links", UNSET))


        create_record_request = cls(
            values=values,
            links=links,
        )

        return create_record_request

