from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.greeting_image_dto import GreetingImageDto
  from ..models.quick_reply_item_dto import QuickReplyItemDto





T = TypeVar("T", bound="ZaloPersonalSettingsDto")



@_attrs_define
class ZaloPersonalSettingsDto:
    

    is_enabled: bool | Unset = UNSET
    auto_reply_when_offline: bool | Unset = UNSET
    offline_reply_message: None | str | Unset = UNSET
    greeting_enabled: bool | Unset = UNSET
    greeting_message: None | str | Unset = UNSET
    greeting_by_schedule: bool | Unset = UNSET
    greeting_message_online: None | str | Unset = UNSET
    greeting_message_offline: None | str | Unset = UNSET
    quick_replies_enabled: bool | Unset = UNSET
    quick_replies: list[QuickReplyItemDto] | None | Unset = UNSET
    greeting_skip_when_bot: bool | Unset = UNSET
    friend_request_enabled: bool | Unset = UNSET
    friend_auto_accept: bool | Unset = UNSET
    friend_welcome_message: None | str | Unset = UNSET
    greeting_images: list[GreetingImageDto] | None | Unset = UNSET
    greeting_images_online: list[GreetingImageDto] | None | Unset = UNSET
    greeting_images_offline: list[GreetingImageDto] | None | Unset = UNSET
    friend_welcome_images: list[GreetingImageDto] | None | Unset = UNSET
    updated_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    updated_by: None | Unset | UUID = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.greeting_image_dto import GreetingImageDto # noqa: PLC0415
        from ..models.quick_reply_item_dto import QuickReplyItemDto # noqa: PLC0415
        is_enabled = self.is_enabled

        auto_reply_when_offline = self.auto_reply_when_offline

        offline_reply_message: None | str | Unset
        if isinstance(self.offline_reply_message, Unset):
            offline_reply_message = UNSET
        else:
            offline_reply_message = self.offline_reply_message

        greeting_enabled = self.greeting_enabled

        greeting_message: None | str | Unset
        if isinstance(self.greeting_message, Unset):
            greeting_message = UNSET
        else:
            greeting_message = self.greeting_message

        greeting_by_schedule = self.greeting_by_schedule

        greeting_message_online: None | str | Unset
        if isinstance(self.greeting_message_online, Unset):
            greeting_message_online = UNSET
        else:
            greeting_message_online = self.greeting_message_online

        greeting_message_offline: None | str | Unset
        if isinstance(self.greeting_message_offline, Unset):
            greeting_message_offline = UNSET
        else:
            greeting_message_offline = self.greeting_message_offline

        quick_replies_enabled = self.quick_replies_enabled

        quick_replies: list[dict[str, Any]] | None | Unset
        if isinstance(self.quick_replies, Unset):
            quick_replies = UNSET
        elif isinstance(self.quick_replies, list):
            quick_replies = []
            for quick_replies_type_0_item_data in self.quick_replies:
                quick_replies_type_0_item = quick_replies_type_0_item_data.to_dict()
                quick_replies.append(quick_replies_type_0_item)


        else:
            quick_replies = self.quick_replies

        greeting_skip_when_bot = self.greeting_skip_when_bot

        friend_request_enabled = self.friend_request_enabled

        friend_auto_accept = self.friend_auto_accept

        friend_welcome_message: None | str | Unset
        if isinstance(self.friend_welcome_message, Unset):
            friend_welcome_message = UNSET
        else:
            friend_welcome_message = self.friend_welcome_message

        greeting_images: list[dict[str, Any]] | None | Unset
        if isinstance(self.greeting_images, Unset):
            greeting_images = UNSET
        elif isinstance(self.greeting_images, list):
            greeting_images = []
            for greeting_images_type_0_item_data in self.greeting_images:
                greeting_images_type_0_item = greeting_images_type_0_item_data.to_dict()
                greeting_images.append(greeting_images_type_0_item)


        else:
            greeting_images = self.greeting_images

        greeting_images_online: list[dict[str, Any]] | None | Unset
        if isinstance(self.greeting_images_online, Unset):
            greeting_images_online = UNSET
        elif isinstance(self.greeting_images_online, list):
            greeting_images_online = []
            for greeting_images_online_type_0_item_data in self.greeting_images_online:
                greeting_images_online_type_0_item = greeting_images_online_type_0_item_data.to_dict()
                greeting_images_online.append(greeting_images_online_type_0_item)


        else:
            greeting_images_online = self.greeting_images_online

        greeting_images_offline: list[dict[str, Any]] | None | Unset
        if isinstance(self.greeting_images_offline, Unset):
            greeting_images_offline = UNSET
        elif isinstance(self.greeting_images_offline, list):
            greeting_images_offline = []
            for greeting_images_offline_type_0_item_data in self.greeting_images_offline:
                greeting_images_offline_type_0_item = greeting_images_offline_type_0_item_data.to_dict()
                greeting_images_offline.append(greeting_images_offline_type_0_item)


        else:
            greeting_images_offline = self.greeting_images_offline

        friend_welcome_images: list[dict[str, Any]] | None | Unset
        if isinstance(self.friend_welcome_images, Unset):
            friend_welcome_images = UNSET
        elif isinstance(self.friend_welcome_images, list):
            friend_welcome_images = []
            for friend_welcome_images_type_0_item_data in self.friend_welcome_images:
                friend_welcome_images_type_0_item = friend_welcome_images_type_0_item_data.to_dict()
                friend_welcome_images.append(friend_welcome_images_type_0_item)


        else:
            friend_welcome_images = self.friend_welcome_images

        updated_at: None | str | Unset
        if isinstance(self.updated_at, Unset):
            updated_at = UNSET
        elif isinstance(self.updated_at, datetime.datetime):
            updated_at = self.updated_at.isoformat()
        else:
            updated_at = self.updated_at

        updated_by: None | str | Unset
        if isinstance(self.updated_by, Unset):
            updated_by = UNSET
        elif isinstance(self.updated_by, UUID):
            updated_by = str(self.updated_by)
        else:
            updated_by = self.updated_by


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if is_enabled is not UNSET:
            field_dict["isEnabled"] = is_enabled
        if auto_reply_when_offline is not UNSET:
            field_dict["autoReplyWhenOffline"] = auto_reply_when_offline
        if offline_reply_message is not UNSET:
            field_dict["offlineReplyMessage"] = offline_reply_message
        if greeting_enabled is not UNSET:
            field_dict["greetingEnabled"] = greeting_enabled
        if greeting_message is not UNSET:
            field_dict["greetingMessage"] = greeting_message
        if greeting_by_schedule is not UNSET:
            field_dict["greetingBySchedule"] = greeting_by_schedule
        if greeting_message_online is not UNSET:
            field_dict["greetingMessageOnline"] = greeting_message_online
        if greeting_message_offline is not UNSET:
            field_dict["greetingMessageOffline"] = greeting_message_offline
        if quick_replies_enabled is not UNSET:
            field_dict["quickRepliesEnabled"] = quick_replies_enabled
        if quick_replies is not UNSET:
            field_dict["quickReplies"] = quick_replies
        if greeting_skip_when_bot is not UNSET:
            field_dict["greetingSkipWhenBot"] = greeting_skip_when_bot
        if friend_request_enabled is not UNSET:
            field_dict["friendRequestEnabled"] = friend_request_enabled
        if friend_auto_accept is not UNSET:
            field_dict["friendAutoAccept"] = friend_auto_accept
        if friend_welcome_message is not UNSET:
            field_dict["friendWelcomeMessage"] = friend_welcome_message
        if greeting_images is not UNSET:
            field_dict["greetingImages"] = greeting_images
        if greeting_images_online is not UNSET:
            field_dict["greetingImagesOnline"] = greeting_images_online
        if greeting_images_offline is not UNSET:
            field_dict["greetingImagesOffline"] = greeting_images_offline
        if friend_welcome_images is not UNSET:
            field_dict["friendWelcomeImages"] = friend_welcome_images
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if updated_by is not UNSET:
            field_dict["updatedBy"] = updated_by

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.greeting_image_dto import GreetingImageDto # noqa: PLC0415
        from ..models.quick_reply_item_dto import QuickReplyItemDto # noqa: PLC0415
        d = dict(src_dict)
        is_enabled = d.pop("isEnabled", UNSET)

        auto_reply_when_offline = d.pop("autoReplyWhenOffline", UNSET)

        def _parse_offline_reply_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offline_reply_message = _parse_offline_reply_message(d.pop("offlineReplyMessage", UNSET))


        greeting_enabled = d.pop("greetingEnabled", UNSET)

        def _parse_greeting_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        greeting_message = _parse_greeting_message(d.pop("greetingMessage", UNSET))


        greeting_by_schedule = d.pop("greetingBySchedule", UNSET)

        def _parse_greeting_message_online(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        greeting_message_online = _parse_greeting_message_online(d.pop("greetingMessageOnline", UNSET))


        def _parse_greeting_message_offline(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        greeting_message_offline = _parse_greeting_message_offline(d.pop("greetingMessageOffline", UNSET))


        quick_replies_enabled = d.pop("quickRepliesEnabled", UNSET)

        def _parse_quick_replies(data: object) -> list[QuickReplyItemDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                quick_replies_type_0 = []
                _quick_replies_type_0 = data
                for quick_replies_type_0_item_data in (_quick_replies_type_0):
                    quick_replies_type_0_item = QuickReplyItemDto.from_dict(quick_replies_type_0_item_data)



                    quick_replies_type_0.append(quick_replies_type_0_item)

                return quick_replies_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[QuickReplyItemDto] | None | Unset, data)

        quick_replies = _parse_quick_replies(d.pop("quickReplies", UNSET))


        greeting_skip_when_bot = d.pop("greetingSkipWhenBot", UNSET)

        friend_request_enabled = d.pop("friendRequestEnabled", UNSET)

        friend_auto_accept = d.pop("friendAutoAccept", UNSET)

        def _parse_friend_welcome_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        friend_welcome_message = _parse_friend_welcome_message(d.pop("friendWelcomeMessage", UNSET))


        def _parse_greeting_images(data: object) -> list[GreetingImageDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                greeting_images_type_0 = []
                _greeting_images_type_0 = data
                for greeting_images_type_0_item_data in (_greeting_images_type_0):
                    greeting_images_type_0_item = GreetingImageDto.from_dict(greeting_images_type_0_item_data)



                    greeting_images_type_0.append(greeting_images_type_0_item)

                return greeting_images_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GreetingImageDto] | None | Unset, data)

        greeting_images = _parse_greeting_images(d.pop("greetingImages", UNSET))


        def _parse_greeting_images_online(data: object) -> list[GreetingImageDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                greeting_images_online_type_0 = []
                _greeting_images_online_type_0 = data
                for greeting_images_online_type_0_item_data in (_greeting_images_online_type_0):
                    greeting_images_online_type_0_item = GreetingImageDto.from_dict(greeting_images_online_type_0_item_data)



                    greeting_images_online_type_0.append(greeting_images_online_type_0_item)

                return greeting_images_online_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GreetingImageDto] | None | Unset, data)

        greeting_images_online = _parse_greeting_images_online(d.pop("greetingImagesOnline", UNSET))


        def _parse_greeting_images_offline(data: object) -> list[GreetingImageDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                greeting_images_offline_type_0 = []
                _greeting_images_offline_type_0 = data
                for greeting_images_offline_type_0_item_data in (_greeting_images_offline_type_0):
                    greeting_images_offline_type_0_item = GreetingImageDto.from_dict(greeting_images_offline_type_0_item_data)



                    greeting_images_offline_type_0.append(greeting_images_offline_type_0_item)

                return greeting_images_offline_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GreetingImageDto] | None | Unset, data)

        greeting_images_offline = _parse_greeting_images_offline(d.pop("greetingImagesOffline", UNSET))


        def _parse_friend_welcome_images(data: object) -> list[GreetingImageDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                friend_welcome_images_type_0 = []
                _friend_welcome_images_type_0 = data
                for friend_welcome_images_type_0_item_data in (_friend_welcome_images_type_0):
                    friend_welcome_images_type_0_item = GreetingImageDto.from_dict(friend_welcome_images_type_0_item_data)



                    friend_welcome_images_type_0.append(friend_welcome_images_type_0_item)

                return friend_welcome_images_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[GreetingImageDto] | None | Unset, data)

        friend_welcome_images = _parse_friend_welcome_images(d.pop("friendWelcomeImages", UNSET))


        def _parse_updated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)



                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        updated_at = _parse_updated_at(d.pop("updatedAt", UNSET))


        def _parse_updated_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_by_type_0 = UUID(data)



                return updated_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        updated_by = _parse_updated_by(d.pop("updatedBy", UNSET))


        zalo_personal_settings_dto = cls(
            is_enabled=is_enabled,
            auto_reply_when_offline=auto_reply_when_offline,
            offline_reply_message=offline_reply_message,
            greeting_enabled=greeting_enabled,
            greeting_message=greeting_message,
            greeting_by_schedule=greeting_by_schedule,
            greeting_message_online=greeting_message_online,
            greeting_message_offline=greeting_message_offline,
            quick_replies_enabled=quick_replies_enabled,
            quick_replies=quick_replies,
            greeting_skip_when_bot=greeting_skip_when_bot,
            friend_request_enabled=friend_request_enabled,
            friend_auto_accept=friend_auto_accept,
            friend_welcome_message=friend_welcome_message,
            greeting_images=greeting_images,
            greeting_images_online=greeting_images_online,
            greeting_images_offline=greeting_images_offline,
            friend_welcome_images=friend_welcome_images,
            updated_at=updated_at,
            updated_by=updated_by,
        )

        return zalo_personal_settings_dto

