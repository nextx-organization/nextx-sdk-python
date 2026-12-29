from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="LeadLifecycleDto")



@_attrs_define
class LeadLifecycleDto:
    

    stage: None | str | Unset = UNSET
    """ Bước """
    leads: int | Unset = UNSET
    """ Số lead """





    def to_dict(self) -> dict[str, Any]:
        stage: None | str | Unset
        if isinstance(self.stage, Unset):
            stage = UNSET
        else:
            stage = self.stage

        leads = self.leads


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if stage is not UNSET:
            field_dict["stage"] = stage
        if leads is not UNSET:
            field_dict["leads"] = leads

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_stage(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stage = _parse_stage(d.pop("stage", UNSET))


        leads = d.pop("leads", UNSET)

        lead_lifecycle_dto = cls(
            stage=stage,
            leads=leads,
        )

        return lead_lifecycle_dto

