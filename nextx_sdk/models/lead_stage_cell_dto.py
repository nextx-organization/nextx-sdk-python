from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="LeadStageCellDto")



@_attrs_define
class LeadStageCellDto:
    

    status_id: None | Unset | UUID = UNSET
    """ Id trạng thái """
    leads: int | Unset = UNSET
    """ Số lead """





    def to_dict(self) -> dict[str, Any]:
        status_id: None | str | Unset
        if isinstance(self.status_id, Unset):
            status_id = UNSET
        elif isinstance(self.status_id, UUID):
            status_id = str(self.status_id)
        else:
            status_id = self.status_id

        leads = self.leads


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if status_id is not UNSET:
            field_dict["statusId"] = status_id
        if leads is not UNSET:
            field_dict["leads"] = leads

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


        leads = d.pop("leads", UNSET)

        lead_stage_cell_dto = cls(
            status_id=status_id,
            leads=leads,
        )

        return lead_stage_cell_dto

