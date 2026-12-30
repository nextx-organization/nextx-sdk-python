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
  from ..models.audience_filter_dto import AudienceFilterDto





T = TypeVar("T", bound="SmsCampaignDto")



@_attrs_define
class SmsCampaignDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    template_id: None | Unset | UUID = UNSET
    """ Id mẫu """
    audience_filter: AudienceFilterDto | Unset = UNSET
    status: None | str | Unset = UNSET
    """ Trạng thái """
    sent_count: int | Unset = UNSET
    """ Số đã gửi """
    delivered_count: int | Unset = UNSET
    """ Số đã tới nơi """
    failed_count: int | Unset = UNSET
    """ Số lần lỗi """
    scheduled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hẹn """
    sent_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gửi """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    audience_config: Any | Unset = UNSET
    """ Cấu hình tệp người nhận: nguồn và bộ lọc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.audience_filter_dto import AudienceFilterDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        template_id: None | str | Unset
        if isinstance(self.template_id, Unset):
            template_id = UNSET
        elif isinstance(self.template_id, UUID):
            template_id = str(self.template_id)
        else:
            template_id = self.template_id

        audience_filter: dict[str, Any] | Unset = UNSET
        if not isinstance(self.audience_filter, Unset):
            audience_filter = self.audience_filter.to_dict()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        sent_count = self.sent_count

        delivered_count = self.delivered_count

        failed_count = self.failed_count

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

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        audience_config = self.audience_config


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if template_id is not UNSET:
            field_dict["templateId"] = template_id
        if audience_filter is not UNSET:
            field_dict["audienceFilter"] = audience_filter
        if status is not UNSET:
            field_dict["status"] = status
        if sent_count is not UNSET:
            field_dict["sentCount"] = sent_count
        if delivered_count is not UNSET:
            field_dict["deliveredCount"] = delivered_count
        if failed_count is not UNSET:
            field_dict["failedCount"] = failed_count
        if scheduled_at is not UNSET:
            field_dict["scheduledAt"] = scheduled_at
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if audience_config is not UNSET:
            field_dict["audienceConfig"] = audience_config

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audience_filter_dto import AudienceFilterDto # noqa: PLC0415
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


        _audience_filter = d.pop("audienceFilter", UNSET)
        audience_filter: AudienceFilterDto | Unset
        if isinstance(_audience_filter,  Unset):
            audience_filter = UNSET
        else:
            audience_filter = AudienceFilterDto.from_dict(_audience_filter)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        sent_count = d.pop("sentCount", UNSET)

        delivered_count = d.pop("deliveredCount", UNSET)

        failed_count = d.pop("failedCount", UNSET)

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




        audience_config = d.pop("audienceConfig", UNSET)

        sms_campaign_dto = cls(
            id=id,
            name=name,
            template_id=template_id,
            audience_filter=audience_filter,
            status=status,
            sent_count=sent_count,
            delivered_count=delivered_count,
            failed_count=failed_count,
            scheduled_at=scheduled_at,
            sent_at=sent_at,
            created_at=created_at,
            updated_at=updated_at,
            audience_config=audience_config,
        )

        return sms_campaign_dto

