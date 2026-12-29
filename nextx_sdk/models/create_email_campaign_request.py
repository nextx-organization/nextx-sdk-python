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
  from ..models.create_email_campaign_request_merge_tags_type_0 import CreateEmailCampaignRequestMergeTagsType0





T = TypeVar("T", bound="CreateEmailCampaignRequest")



@_attrs_define
class CreateEmailCampaignRequest:
    

    name: None | str
    """ Tên """
    subject: None | str
    """ Tiêu đề """
    sender_profile_id: UUID
    """ Id hồ sơ người gửi email """
    preview_text: None | str | Unset = UNSET
    """ Dòng xem trước của email """
    template_id: None | Unset | UUID = UNSET
    """ Id mẫu """
    audience_filter: AudienceFilterDto | Unset = UNSET
    ab_test_enabled: bool | Unset = UNSET
    """ Bật thử A/B tiêu đề """
    ab_subject_variant: None | str | Unset = UNSET
    """ Tiêu đề email của phương án B """
    ab_split_pct: int | None | Unset = UNSET
    """ Tỷ lệ người nhận của bản thử A/B, tính theo % """
    scheduled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hẹn """
    merge_tags: CreateEmailCampaignRequestMergeTagsType0 | None | Unset = UNSET
    """ Giá trị thay vào chỗ trống trong mẫu """
    audience_config: Any | Unset = UNSET
    """ Cấu hình tệp người nhận: nguồn và bộ lọc """





    def to_dict(self) -> dict[str, Any]:
        from ..models.audience_filter_dto import AudienceFilterDto # noqa: PLC0415
        from ..models.create_email_campaign_request_merge_tags_type_0 import CreateEmailCampaignRequestMergeTagsType0 # noqa: PLC0415
        name: None | str
        name = self.name

        subject: None | str
        subject = self.subject

        sender_profile_id = str(self.sender_profile_id)

        preview_text: None | str | Unset
        if isinstance(self.preview_text, Unset):
            preview_text = UNSET
        else:
            preview_text = self.preview_text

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

        ab_test_enabled = self.ab_test_enabled

        ab_subject_variant: None | str | Unset
        if isinstance(self.ab_subject_variant, Unset):
            ab_subject_variant = UNSET
        else:
            ab_subject_variant = self.ab_subject_variant

        ab_split_pct: int | None | Unset
        if isinstance(self.ab_split_pct, Unset):
            ab_split_pct = UNSET
        else:
            ab_split_pct = self.ab_split_pct

        scheduled_at: None | str | Unset
        if isinstance(self.scheduled_at, Unset):
            scheduled_at = UNSET
        elif isinstance(self.scheduled_at, datetime.datetime):
            scheduled_at = self.scheduled_at.isoformat()
        else:
            scheduled_at = self.scheduled_at

        merge_tags: dict[str, Any] | None | Unset
        if isinstance(self.merge_tags, Unset):
            merge_tags = UNSET
        elif isinstance(self.merge_tags, CreateEmailCampaignRequestMergeTagsType0):
            merge_tags = self.merge_tags.to_dict()
        else:
            merge_tags = self.merge_tags

        audience_config = self.audience_config


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "subject": subject,
            "senderProfileId": sender_profile_id,
        })
        if preview_text is not UNSET:
            field_dict["previewText"] = preview_text
        if template_id is not UNSET:
            field_dict["templateId"] = template_id
        if audience_filter is not UNSET:
            field_dict["audienceFilter"] = audience_filter
        if ab_test_enabled is not UNSET:
            field_dict["abTestEnabled"] = ab_test_enabled
        if ab_subject_variant is not UNSET:
            field_dict["abSubjectVariant"] = ab_subject_variant
        if ab_split_pct is not UNSET:
            field_dict["abSplitPct"] = ab_split_pct
        if scheduled_at is not UNSET:
            field_dict["scheduledAt"] = scheduled_at
        if merge_tags is not UNSET:
            field_dict["mergeTags"] = merge_tags
        if audience_config is not UNSET:
            field_dict["audienceConfig"] = audience_config

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.audience_filter_dto import AudienceFilterDto # noqa: PLC0415
        from ..models.create_email_campaign_request_merge_tags_type_0 import CreateEmailCampaignRequestMergeTagsType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_subject(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        subject = _parse_subject(d.pop("subject"))


        sender_profile_id = UUID(d.pop("senderProfileId"))




        def _parse_preview_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        preview_text = _parse_preview_text(d.pop("previewText", UNSET))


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




        ab_test_enabled = d.pop("abTestEnabled", UNSET)

        def _parse_ab_subject_variant(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ab_subject_variant = _parse_ab_subject_variant(d.pop("abSubjectVariant", UNSET))


        def _parse_ab_split_pct(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        ab_split_pct = _parse_ab_split_pct(d.pop("abSplitPct", UNSET))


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


        def _parse_merge_tags(data: object) -> CreateEmailCampaignRequestMergeTagsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                merge_tags_type_0 = CreateEmailCampaignRequestMergeTagsType0.from_dict(data)



                return merge_tags_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateEmailCampaignRequestMergeTagsType0 | None | Unset, data)

        merge_tags = _parse_merge_tags(d.pop("mergeTags", UNSET))


        audience_config = d.pop("audienceConfig", UNSET)

        create_email_campaign_request = cls(
            name=name,
            subject=subject,
            sender_profile_id=sender_profile_id,
            preview_text=preview_text,
            template_id=template_id,
            audience_filter=audience_filter,
            ab_test_enabled=ab_test_enabled,
            ab_subject_variant=ab_subject_variant,
            ab_split_pct=ab_split_pct,
            scheduled_at=scheduled_at,
            merge_tags=merge_tags,
            audience_config=audience_config,
        )

        return create_email_campaign_request

