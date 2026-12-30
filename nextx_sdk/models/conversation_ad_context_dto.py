from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ConversationAdContextDto")



@_attrs_define
class ConversationAdContextDto:
    

    ad_id: None | str | Unset = UNSET
    """ Id mẫu quảng cáo đưa khách tới """
    ad_title: None | str | Unset = UNSET
    """ Tiêu đề quảng cáo """
    ad_photo_url: None | str | Unset = UNSET
    """ Ảnh quảng cáo """
    ad_campaign_id: None | str | Unset = UNSET
    """ Id chiến dịch quảng cáo """
    ad_platform: None | str | Unset = UNSET
    """ Nền tảng quảng cáo """
    ad_post_id: None | str | Unset = UNSET
    """ Id bài quảng cáo """





    def to_dict(self) -> dict[str, Any]:
        ad_id: None | str | Unset
        if isinstance(self.ad_id, Unset):
            ad_id = UNSET
        else:
            ad_id = self.ad_id

        ad_title: None | str | Unset
        if isinstance(self.ad_title, Unset):
            ad_title = UNSET
        else:
            ad_title = self.ad_title

        ad_photo_url: None | str | Unset
        if isinstance(self.ad_photo_url, Unset):
            ad_photo_url = UNSET
        else:
            ad_photo_url = self.ad_photo_url

        ad_campaign_id: None | str | Unset
        if isinstance(self.ad_campaign_id, Unset):
            ad_campaign_id = UNSET
        else:
            ad_campaign_id = self.ad_campaign_id

        ad_platform: None | str | Unset
        if isinstance(self.ad_platform, Unset):
            ad_platform = UNSET
        else:
            ad_platform = self.ad_platform

        ad_post_id: None | str | Unset
        if isinstance(self.ad_post_id, Unset):
            ad_post_id = UNSET
        else:
            ad_post_id = self.ad_post_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if ad_id is not UNSET:
            field_dict["adId"] = ad_id
        if ad_title is not UNSET:
            field_dict["adTitle"] = ad_title
        if ad_photo_url is not UNSET:
            field_dict["adPhotoUrl"] = ad_photo_url
        if ad_campaign_id is not UNSET:
            field_dict["adCampaignId"] = ad_campaign_id
        if ad_platform is not UNSET:
            field_dict["adPlatform"] = ad_platform
        if ad_post_id is not UNSET:
            field_dict["adPostId"] = ad_post_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_ad_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_id = _parse_ad_id(d.pop("adId", UNSET))


        def _parse_ad_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_title = _parse_ad_title(d.pop("adTitle", UNSET))


        def _parse_ad_photo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_photo_url = _parse_ad_photo_url(d.pop("adPhotoUrl", UNSET))


        def _parse_ad_campaign_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_campaign_id = _parse_ad_campaign_id(d.pop("adCampaignId", UNSET))


        def _parse_ad_platform(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_platform = _parse_ad_platform(d.pop("adPlatform", UNSET))


        def _parse_ad_post_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_post_id = _parse_ad_post_id(d.pop("adPostId", UNSET))


        conversation_ad_context_dto = cls(
            ad_id=ad_id,
            ad_title=ad_title,
            ad_photo_url=ad_photo_url,
            ad_campaign_id=ad_campaign_id,
            ad_platform=ad_platform,
            ad_post_id=ad_post_id,
        )

        return conversation_ad_context_dto

