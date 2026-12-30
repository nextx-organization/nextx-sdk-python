from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.effective_sla_preview_dto_channel_type import check_effective_sla_preview_dto_channel_type
from ..models.effective_sla_preview_dto_channel_type import EffectiveSlaPreviewDtoChannelType
from ..models.effective_sla_preview_dto_kind import check_effective_sla_preview_dto_kind
from ..models.effective_sla_preview_dto_kind import EffectiveSlaPreviewDtoKind
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="EffectiveSlaPreviewDto")



@_attrs_define
class EffectiveSlaPreviewDto:
    

    channel_type: EffectiveSlaPreviewDtoChannelType | Unset = UNSET
    """ Loại kênh """
    kind: EffectiveSlaPreviewDtoKind | Unset = UNSET
    """ Loại """
    sla_enabled: bool | Unset = UNSET
    first_response_minutes: int | Unset = UNSET
    resolution_sla_enabled: bool | Unset = UNSET
    resolution_minutes: int | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        channel_type: str | Unset = UNSET
        if not isinstance(self.channel_type, Unset):
            channel_type = self.channel_type


        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        sla_enabled = self.sla_enabled

        first_response_minutes = self.first_response_minutes

        resolution_sla_enabled = self.resolution_sla_enabled

        resolution_minutes = self.resolution_minutes


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if kind is not UNSET:
            field_dict["kind"] = kind
        if sla_enabled is not UNSET:
            field_dict["slaEnabled"] = sla_enabled
        if first_response_minutes is not UNSET:
            field_dict["firstResponseMinutes"] = first_response_minutes
        if resolution_sla_enabled is not UNSET:
            field_dict["resolutionSlaEnabled"] = resolution_sla_enabled
        if resolution_minutes is not UNSET:
            field_dict["resolutionMinutes"] = resolution_minutes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _channel_type = d.pop("channelType", UNSET)
        channel_type: EffectiveSlaPreviewDtoChannelType | Unset
        if isinstance(_channel_type,  Unset):
            channel_type = UNSET
        else:
            channel_type = check_effective_sla_preview_dto_channel_type(_channel_type)




        _kind = d.pop("kind", UNSET)
        kind: EffectiveSlaPreviewDtoKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_effective_sla_preview_dto_kind(_kind)




        sla_enabled = d.pop("slaEnabled", UNSET)

        first_response_minutes = d.pop("firstResponseMinutes", UNSET)

        resolution_sla_enabled = d.pop("resolutionSlaEnabled", UNSET)

        resolution_minutes = d.pop("resolutionMinutes", UNSET)

        effective_sla_preview_dto = cls(
            channel_type=channel_type,
            kind=kind,
            sla_enabled=sla_enabled,
            first_response_minutes=first_response_minutes,
            resolution_sla_enabled=resolution_sla_enabled,
            resolution_minutes=resolution_minutes,
        )

        return effective_sla_preview_dto

