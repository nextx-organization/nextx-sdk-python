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






T = TypeVar("T", bound="CampaignMessageDto")



@_attrs_define
class CampaignMessageDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    channel: None | str | Unset = UNSET
    """ Kênh """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    subject: None | str | Unset = UNSET
    """ Tiêu đề """
    content: None | str | Unset = UNSET
    """ Nội dung """
    template_id: None | Unset | UUID = UNSET
    """ Id mẫu """
    sender_profile_id: None | Unset | UUID = UNSET
    """ Id hồ sơ người gửi email """
    scheduled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hẹn """
    sent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gửi """
    marketing_campaign_id: None | Unset | UUID = UNSET
    """ Id chiến dịch tương ứng trong Marketing """
    stats_json: None | str | Unset = UNSET
    """ Số liệu gửi tin, dạng chuỗi JSON """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        channel: None | str | Unset
        if isinstance(self.channel, Unset):
            channel = UNSET
        else:
            channel = self.channel

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        subject: None | str | Unset
        if isinstance(self.subject, Unset):
            subject = UNSET
        else:
            subject = self.subject

        content: None | str | Unset
        if isinstance(self.content, Unset):
            content = UNSET
        else:
            content = self.content

        template_id: None | str | Unset
        if isinstance(self.template_id, Unset):
            template_id = UNSET
        elif isinstance(self.template_id, UUID):
            template_id = str(self.template_id)
        else:
            template_id = self.template_id

        sender_profile_id: None | str | Unset
        if isinstance(self.sender_profile_id, Unset):
            sender_profile_id = UNSET
        elif isinstance(self.sender_profile_id, UUID):
            sender_profile_id = str(self.sender_profile_id)
        else:
            sender_profile_id = self.sender_profile_id

        scheduled_at: None | str | Unset
        if isinstance(self.scheduled_at, Unset):
            scheduled_at = UNSET
        elif isinstance(self.scheduled_at, datetime.datetime):
            scheduled_at = self.scheduled_at.isoformat()
        else:
            scheduled_at = self.scheduled_at

        sent_at: None | str | Unset
        if isinstance(self.sent_at, Unset):
            sent_at = UNSET
        elif isinstance(self.sent_at, datetime.datetime):
            sent_at = self.sent_at.isoformat()
        else:
            sent_at = self.sent_at

        marketing_campaign_id: None | str | Unset
        if isinstance(self.marketing_campaign_id, Unset):
            marketing_campaign_id = UNSET
        elif isinstance(self.marketing_campaign_id, UUID):
            marketing_campaign_id = str(self.marketing_campaign_id)
        else:
            marketing_campaign_id = self.marketing_campaign_id

        stats_json: None | str | Unset
        if isinstance(self.stats_json, Unset):
            stats_json = UNSET
        else:
            stats_json = self.stats_json

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if channel is not UNSET:
            field_dict["channel"] = channel
        if status is not UNSET:
            field_dict["status"] = status
        if subject is not UNSET:
            field_dict["subject"] = subject
        if content is not UNSET:
            field_dict["content"] = content
        if template_id is not UNSET:
            field_dict["templateId"] = template_id
        if sender_profile_id is not UNSET:
            field_dict["senderProfileId"] = sender_profile_id
        if scheduled_at is not UNSET:
            field_dict["scheduledAt"] = scheduled_at
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if marketing_campaign_id is not UNSET:
            field_dict["marketingCampaignId"] = marketing_campaign_id
        if stats_json is not UNSET:
            field_dict["statsJson"] = stats_json
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_channel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel = _parse_channel(d.pop("channel", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_subject(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        subject = _parse_subject(d.pop("subject", UNSET))


        def _parse_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content = _parse_content(d.pop("content", UNSET))


        def _parse_template_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                template_id_type_0 = UUID(data)



                return template_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        template_id = _parse_template_id(d.pop("templateId", UNSET))


        def _parse_sender_profile_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sender_profile_id_type_0 = UUID(data)



                return sender_profile_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        sender_profile_id = _parse_sender_profile_id(d.pop("senderProfileId", UNSET))


        def _parse_scheduled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                scheduled_at_type_0 = datetime.datetime.fromisoformat(data)



                return scheduled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        scheduled_at = _parse_scheduled_at(d.pop("scheduledAt", UNSET))


        def _parse_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sent_at_type_0 = datetime.datetime.fromisoformat(data)



                return sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        sent_at = _parse_sent_at(d.pop("sentAt", UNSET))


        def _parse_marketing_campaign_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                marketing_campaign_id_type_0 = UUID(data)



                return marketing_campaign_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        marketing_campaign_id = _parse_marketing_campaign_id(d.pop("marketingCampaignId", UNSET))


        def _parse_stats_json(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stats_json = _parse_stats_json(d.pop("statsJson", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        campaign_message_dto = cls(
            id=id,
            channel=channel,
            status=status,
            subject=subject,
            content=content,
            template_id=template_id,
            sender_profile_id=sender_profile_id,
            scheduled_at=scheduled_at,
            sent_at=sent_at,
            marketing_campaign_id=marketing_campaign_id,
            stats_json=stats_json,
            created_at=created_at,
        )

        return campaign_message_dto

