from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="LeadStageDto")



@_attrs_define
class LeadStageDto:
    

    status_id: None | Unset | UUID = UNSET
    """ Id trạng thái """
    name: None | str | Unset = UNSET
    """ Tên """
    color: None | str | Unset = UNSET
    """ Màu hiển thị """
    leads: int | Unset = UNSET
    """ Số lead """
    share: float | Unset = UNSET
    """ Tỷ trọng, % """





    def to_dict(self) -> dict[str, Any]:
        status_id: None | str | Unset
        if isinstance(self.status_id, Unset):
            status_id = UNSET
        elif isinstance(self.status_id, UUID):
            status_id = str(self.status_id)
        else:
            status_id = self.status_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        leads = self.leads

        share = self.share


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if status_id is not UNSET:
            field_dict["statusId"] = status_id
        if name is not UNSET:
            field_dict["name"] = name
        if color is not UNSET:
            field_dict["color"] = color
        if leads is not UNSET:
            field_dict["leads"] = leads
        if share is not UNSET:
            field_dict["share"] = share

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_status_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_id_type_0 = UUID(data)



                return status_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        status_id = _parse_status_id(d.pop("statusId", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        leads = d.pop("leads", UNSET)

        share = d.pop("share", UNSET)

        lead_stage_dto = cls(
            status_id=status_id,
            name=name,
            color=color,
            leads=leads,
            share=share,
        )

        return lead_stage_dto

