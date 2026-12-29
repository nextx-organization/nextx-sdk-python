from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.set_lifecycle_stage_request_stage import check_set_lifecycle_stage_request_stage
from ..models.set_lifecycle_stage_request_stage import SetLifecycleStageRequestStage
from typing import cast






T = TypeVar("T", bound="SetLifecycleStageRequest")



@_attrs_define
class SetLifecycleStageRequest:
    

    stage: SetLifecycleStageRequestStage
    """ Bước """





    def to_dict(self) -> dict[str, Any]:
        stage: str = self.stage


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "stage": stage,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stage = check_set_lifecycle_stage_request_stage(d.pop("stage"))




        set_lifecycle_stage_request = cls(
            stage=stage,
        )

        return set_lifecycle_stage_request

