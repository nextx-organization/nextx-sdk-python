from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.notification_config import NotificationConfig





T = TypeVar("T", bound="NotificationSettingsDto")



@_attrs_define
class NotificationSettingsDto:
    

    notification_config_json: None | str | Unset = UNSET
    """ Cấu hình đã lưu, dạng chuỗi JSON """
    config: NotificationConfig | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.notification_config import NotificationConfig # noqa: PLC0415
        notification_config_json: None | str | Unset
        if isinstance(self.notification_config_json, Unset):
            notification_config_json = UNSET
        else:
            notification_config_json = self.notification_config_json

        config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.config, Unset):
            config = self.config.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if notification_config_json is not UNSET:
            field_dict["notificationConfigJson"] = notification_config_json
        if config is not UNSET:
            field_dict["config"] = config

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.notification_config import NotificationConfig # noqa: PLC0415
        d = dict(src_dict)
        def _parse_notification_config_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notification_config_json = _parse_notification_config_json(d.pop("notificationConfigJson", UNSET))


        _config = d.pop("config", UNSET)
        config: NotificationConfig | Unset
        if isinstance(_config,  Unset):
            config = UNSET
        else:
            config = NotificationConfig.from_dict(_config)




        notification_settings_dto = cls(
            notification_config_json=notification_config_json,
            config=config,
        )

        return notification_settings_dto

