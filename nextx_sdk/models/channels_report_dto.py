from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.channel_report_dto import ChannelReportDto





T = TypeVar("T", bound="ChannelsReportDto")



@_attrs_define
class ChannelsReportDto:
    

    channels: list[ChannelReportDto] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.channel_report_dto import ChannelReportDto # noqa: PLC0415
        channels: list[dict[str, Any]] | None | Unset
        if isinstance(self.channels, Unset):
            channels = UNSET
        elif isinstance(self.channels, list):
            channels = []
            for channels_type_0_item_data in self.channels:
                channels_type_0_item = channels_type_0_item_data.to_dict()
                channels.append(channels_type_0_item)


        else:
            channels = self.channels


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if channels is not UNSET:
            field_dict["channels"] = channels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.channel_report_dto import ChannelReportDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_channels(data: object) -> list[ChannelReportDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                channels_type_0 = []
                _channels_type_0 = data
                for channels_type_0_item_data in (_channels_type_0):
                    channels_type_0_item = ChannelReportDto.from_dict(channels_type_0_item_data)



                    channels_type_0.append(channels_type_0_item)

                return channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ChannelReportDto] | None | Unset, data)

        channels = _parse_channels(d.pop("channels", UNSET))


        channels_report_dto = cls(
            channels=channels,
        )

        return channels_report_dto

