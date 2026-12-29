from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ApplicableZoneDto")



@_attrs_define
class ApplicableZoneDto:
    

    zone_id: UUID
    """ Id khu vực """
    zone_name: None | str
    """ Tên khu vực """





    def to_dict(self) -> dict[str, Any]:
        zone_id = str(self.zone_id)

        zone_name: None | str
        zone_name = self.zone_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "zoneId": zone_id,
            "zoneName": zone_name,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        zone_id = UUID(d.pop("zoneId"))




        def _parse_zone_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        zone_name = _parse_zone_name(d.pop("zoneName"))


        applicable_zone_dto = cls(
            zone_id=zone_id,
            zone_name=zone_name,
        )

        return applicable_zone_dto

