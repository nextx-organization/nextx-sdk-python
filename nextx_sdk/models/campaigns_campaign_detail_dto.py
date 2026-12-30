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
  from ..models.campaign_message_dto import CampaignMessageDto
  from ..models.campaigns_campaign_detail_dto_channel_templates_type_0 import CampaignsCampaignDetailDtoChannelTemplatesType0





T = TypeVar("T", bound="CampaignsCampaignDetailDto")



@_attrs_define
class CampaignsCampaignDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    segment_id: None | Unset | UUID = UNSET
    """ Id tệp khách """
    segment_name: None | str | Unset = UNSET
    """ Tên nhóm khách """
    pipeline_id: None | Unset | UUID = UNSET
    """ Id quy trình bán hàng """
    pipeline_name: None | str | Unset = UNSET
    """ Tên quy trình bán hàng """
    planned_channels: list[str] | None | Unset = UNSET
    """ Các kênh dự kiến gửi """
    manual_member_count: int | Unset = UNSET
    """ Số khách thêm tay vào chiến dịch """
    opportunity_count: int | Unset = UNSET
    """ Số cơ hội bán hàng """
    messages: list[CampaignMessageDto] | None | Unset = UNSET
    """ Các tin gửi của chiến dịch """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    channel_templates: CampaignsCampaignDetailDtoChannelTemplatesType0 | None | Unset = UNSET
    """ Id mẫu tin theo từng kênh """
    objective: None | str | Unset = UNSET
    """ Mục tiêu chiến dịch """
    description: None | str | Unset = UNSET
    """ Mô tả """
    owner_id: None | Unset | UUID = UNSET
    """ Id người phụ trách """
    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.campaign_message_dto import CampaignMessageDto # noqa: PLC0415
        from ..models.campaigns_campaign_detail_dto_channel_templates_type_0 import CampaignsCampaignDetailDtoChannelTemplatesType0 # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        segment_id: None | str | Unset
        if isinstance(self.segment_id, Unset):
            segment_id = UNSET
        elif isinstance(self.segment_id, UUID):
            segment_id = str(self.segment_id)
        else:
            segment_id = self.segment_id

        segment_name: None | str | Unset
        if isinstance(self.segment_name, Unset):
            segment_name = UNSET
        else:
            segment_name = self.segment_name

        pipeline_id: None | str | Unset
        if isinstance(self.pipeline_id, Unset):
            pipeline_id = UNSET
        elif isinstance(self.pipeline_id, UUID):
            pipeline_id = str(self.pipeline_id)
        else:
            pipeline_id = self.pipeline_id

        pipeline_name: None | str | Unset
        if isinstance(self.pipeline_name, Unset):
            pipeline_name = UNSET
        else:
            pipeline_name = self.pipeline_name

        planned_channels: list[str] | None | Unset
        if isinstance(self.planned_channels, Unset):
            planned_channels = UNSET
        elif isinstance(self.planned_channels, list):
            planned_channels = self.planned_channels


        else:
            planned_channels = self.planned_channels

        manual_member_count = self.manual_member_count

        opportunity_count = self.opportunity_count

        messages: list[dict[str, Any]] | None | Unset
        if isinstance(self.messages, Unset):
            messages = UNSET
        elif isinstance(self.messages, list):
            messages = []
            for messages_type_0_item_data in self.messages:
                messages_type_0_item = messages_type_0_item_data.to_dict()
                messages.append(messages_type_0_item)


        else:
            messages = self.messages

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        channel_templates: dict[str, Any] | None | Unset
        if isinstance(self.channel_templates, Unset):
            channel_templates = UNSET
        elif isinstance(self.channel_templates, CampaignsCampaignDetailDtoChannelTemplatesType0):
            channel_templates = self.channel_templates.to_dict()
        else:
            channel_templates = self.channel_templates

        objective: None | str | Unset
        if isinstance(self.objective, Unset):
            objective = UNSET
        else:
            objective = self.objective

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        owner_id: None | str | Unset
        if isinstance(self.owner_id, Unset):
            owner_id = UNSET
        elif isinstance(self.owner_id, UUID):
            owner_id = str(self.owner_id)
        else:
            owner_id = self.owner_id

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status
        if segment_id is not UNSET:
            field_dict["segmentId"] = segment_id
        if segment_name is not UNSET:
            field_dict["segmentName"] = segment_name
        if pipeline_id is not UNSET:
            field_dict["pipelineId"] = pipeline_id
        if pipeline_name is not UNSET:
            field_dict["pipelineName"] = pipeline_name
        if planned_channels is not UNSET:
            field_dict["plannedChannels"] = planned_channels
        if manual_member_count is not UNSET:
            field_dict["manualMemberCount"] = manual_member_count
        if opportunity_count is not UNSET:
            field_dict["opportunityCount"] = opportunity_count
        if messages is not UNSET:
            field_dict["messages"] = messages
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if channel_templates is not UNSET:
            field_dict["channelTemplates"] = channel_templates
        if objective is not UNSET:
            field_dict["objective"] = objective
        if description is not UNSET:
            field_dict["description"] = description
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campaign_message_dto import CampaignMessageDto # noqa: PLC0415
        from ..models.campaigns_campaign_detail_dto_channel_templates_type_0 import CampaignsCampaignDetailDtoChannelTemplatesType0 # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_segment_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                segment_id_type_0 = UUID(data)



                return segment_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        segment_id = _parse_segment_id(d.pop("segmentId", UNSET))


        def _parse_segment_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        segment_name = _parse_segment_name(d.pop("segmentName", UNSET))


        def _parse_pipeline_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pipeline_id_type_0 = UUID(data)



                return pipeline_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        pipeline_id = _parse_pipeline_id(d.pop("pipelineId", UNSET))


        def _parse_pipeline_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pipeline_name = _parse_pipeline_name(d.pop("pipelineName", UNSET))


        def _parse_planned_channels(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                planned_channels_type_0 = cast(list[str], data)

                return planned_channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        planned_channels = _parse_planned_channels(d.pop("plannedChannels", UNSET))


        manual_member_count = d.pop("manualMemberCount", UNSET)

        opportunity_count = d.pop("opportunityCount", UNSET)

        def _parse_messages(data: object) -> list[CampaignMessageDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                messages_type_0 = []
                _messages_type_0 = data
                for messages_type_0_item_data in (_messages_type_0):
                    messages_type_0_item = CampaignMessageDto.from_dict(messages_type_0_item_data)



                    messages_type_0.append(messages_type_0_item)

                return messages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CampaignMessageDto] | None | Unset, data)

        messages = _parse_messages(d.pop("messages", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        def _parse_channel_templates(data: object) -> CampaignsCampaignDetailDtoChannelTemplatesType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                channel_templates_type_0 = CampaignsCampaignDetailDtoChannelTemplatesType0.from_dict(data)



                return channel_templates_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CampaignsCampaignDetailDtoChannelTemplatesType0 | None | Unset, data)

        channel_templates = _parse_channel_templates(d.pop("channelTemplates", UNSET))


        def _parse_objective(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        objective = _parse_objective(d.pop("objective", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_owner_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_id_type_0 = UUID(data)



                return owner_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        owner_id = _parse_owner_id(d.pop("ownerId", UNSET))


        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)



                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))


        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)



                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))


        campaigns_campaign_detail_dto = cls(
            id=id,
            name=name,
            status=status,
            segment_id=segment_id,
            segment_name=segment_name,
            pipeline_id=pipeline_id,
            pipeline_name=pipeline_name,
            planned_channels=planned_channels,
            manual_member_count=manual_member_count,
            opportunity_count=opportunity_count,
            messages=messages,
            created_at=created_at,
            updated_at=updated_at,
            channel_templates=channel_templates,
            objective=objective,
            description=description,
            owner_id=owner_id,
            start_date=start_date,
            end_date=end_date,
        )

        return campaigns_campaign_detail_dto

