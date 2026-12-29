from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sla_policy_dto_channel_type import check_sla_policy_dto_channel_type
from ..models.sla_policy_dto_channel_type import SlaPolicyDtoChannelType
from ..models.sla_policy_dto_kind import check_sla_policy_dto_kind
from ..models.sla_policy_dto_kind import SlaPolicyDtoKind
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="SlaPolicyDto")



@_attrs_define
class SlaPolicyDto:
    

    channel_type: SlaPolicyDtoChannelType | Unset = UNSET
    """ Loại kênh """
    channel_account_id: None | Unset | UUID = UNSET
    """ Id tài khoản kênh: trang Facebook, Zalo OA, gian hàng """
    kind: SlaPolicyDtoKind | Unset = UNSET
    """ Loại """
    sla_enabled: bool | None | Unset = UNSET
    first_response_minutes: int | None | Unset = UNSET
    resolution_sla_enabled: bool | None | Unset = UNSET
    resolution_minutes: int | None | Unset = UNSET
    note: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        channel_type: str | Unset = UNSET
        if not isinstance(self.channel_type, Unset):
            channel_type = self.channel_type


        channel_account_id: None | str | Unset
        if isinstance(self.channel_account_id, Unset):
            channel_account_id = UNSET
        elif isinstance(self.channel_account_id, UUID):
            channel_account_id = str(self.channel_account_id)
        else:
            channel_account_id = self.channel_account_id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        sla_enabled: bool | None | Unset
        if isinstance(self.sla_enabled, Unset):
            sla_enabled = UNSET
        else:
            sla_enabled = self.sla_enabled

        first_response_minutes: int | None | Unset
        if isinstance(self.first_response_minutes, Unset):
            first_response_minutes = UNSET
        else:
            first_response_minutes = self.first_response_minutes

        resolution_sla_enabled: bool | None | Unset
        if isinstance(self.resolution_sla_enabled, Unset):
            resolution_sla_enabled = UNSET
        else:
            resolution_sla_enabled = self.resolution_sla_enabled

        resolution_minutes: int | None | Unset
        if isinstance(self.resolution_minutes, Unset):
            resolution_minutes = UNSET
        else:
            resolution_minutes = self.resolution_minutes

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if channel_account_id is not UNSET:
            field_dict["channelAccountId"] = channel_account_id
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
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _channel_type = d.pop("channelType", UNSET)
        channel_type: SlaPolicyDtoChannelType | Unset
        if isinstance(_channel_type,  Unset):
            channel_type = UNSET
        else:
            channel_type = check_sla_policy_dto_channel_type(_channel_type)




        def _parse_channel_account_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                channel_account_id_type_0 = UUID(data)



                return channel_account_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        channel_account_id = _parse_channel_account_id(d.pop("channelAccountId", UNSET))


        _kind = d.pop("kind", UNSET)
        kind: SlaPolicyDtoKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_sla_policy_dto_kind(_kind)




        def _parse_sla_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        sla_enabled = _parse_sla_enabled(d.pop("slaEnabled", UNSET))


        def _parse_first_response_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        first_response_minutes = _parse_first_response_minutes(d.pop("firstResponseMinutes", UNSET))


        def _parse_resolution_sla_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        resolution_sla_enabled = _parse_resolution_sla_enabled(d.pop("resolutionSlaEnabled", UNSET))


        def _parse_resolution_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        resolution_minutes = _parse_resolution_minutes(d.pop("resolutionMinutes", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        sla_policy_dto = cls(
            channel_type=channel_type,
            channel_account_id=channel_account_id,
            kind=kind,
            sla_enabled=sla_enabled,
            first_response_minutes=first_response_minutes,
            resolution_sla_enabled=resolution_sla_enabled,
            resolution_minutes=resolution_minutes,
            note=note,
        )

        return sla_policy_dto

