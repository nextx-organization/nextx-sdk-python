from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="LeadScoringSettingsDto")



@_attrs_define
class LeadScoringSettingsDto:
    

    hot_threshold: int | Unset = UNSET
    warm_threshold: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        hot_threshold = self.hot_threshold

        warm_threshold = self.warm_threshold


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if hot_threshold is not UNSET:
            field_dict["hotThreshold"] = hot_threshold
        if warm_threshold is not UNSET:
            field_dict["warmThreshold"] = warm_threshold

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hot_threshold = d.pop("hotThreshold", UNSET)

        warm_threshold = d.pop("warmThreshold", UNSET)

        lead_scoring_settings_dto = cls(
            hot_threshold=hot_threshold,
            warm_threshold=warm_threshold,
        )

        return lead_scoring_settings_dto

