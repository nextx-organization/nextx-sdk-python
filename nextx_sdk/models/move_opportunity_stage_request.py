from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from uuid import UUID






T = TypeVar("T", bound="MoveOpportunityStageRequest")



@_attrs_define
class MoveOpportunityStageRequest:
    

    pipeline_stage_id: UUID
    """ Id bước trong quy trình """





    def to_dict(self) -> dict[str, Any]:
        pipeline_stage_id = str(self.pipeline_stage_id)


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "pipelineStageId": pipeline_stage_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        pipeline_stage_id = UUID(d.pop("pipelineStageId"))




        move_opportunity_stage_request = cls(
            pipeline_stage_id=pipeline_stage_id,
        )

        return move_opportunity_stage_request

