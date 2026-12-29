from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ConversationAttributionDto")



@_attrs_define
class ConversationAttributionDto:
    

    channel: None | str | Unset = UNSET
    """ Kênh """
    utm_source: None | str | Unset = UNSET
    """ Giá trị `utm_source` """
    utm_medium: None | str | Unset = UNSET
    """ Giá trị `utm_medium` """
    utm_campaign: None | str | Unset = UNSET
    """ Giá trị `utm_campaign` """
    utm_term: None | str | Unset = UNSET
    """ Giá trị `utm_term` """
    utm_content: None | str | Unset = UNSET
    """ Giá trị `utm_content` """
    ad_platform: None | str | Unset = UNSET
    """ Nền tảng quảng cáo """
    ad_id: None | str | Unset = UNSET
    """ Id mẫu quảng cáo đưa khách tới """
    adset_id: None | str | Unset = UNSET
    """ Id nhóm quảng cáo """
    ad_campaign_id: None | str | Unset = UNSET
    """ Id chiến dịch quảng cáo """
    landing_url: None | str | Unset = UNSET
    """ Trang khách vào đầu tiên """
    referrer_url: None | str | Unset = UNSET
    """ Trang trước khi khách vào """
    has_utm_attribution: bool | Unset = UNSET
    """ Có thông tin UTM """
    has_ad_attribution: bool | Unset = UNSET
    """ Xác định được quảng cáo nguồn """
    captured_at: datetime.datetime | Unset = UNSET
    """ Thời điểm ghi nhận """
    ad_name: None | str | Unset = UNSET
    """ Tên quảng cáo """
    adset_name: None | str | Unset = UNSET
    """ Tên nhóm quảng cáo """
    ad_campaign_name: None | str | Unset = UNSET
    """ Tên chiến dịch quảng cáo """
    ad_title: None | str | Unset = UNSET
    """ Tiêu đề quảng cáo """
    ad_photo_url: None | str | Unset = UNSET
    """ Ảnh quảng cáo """
    ad_post_id: None | str | Unset = UNSET
    """ Id bài quảng cáo """
    attribution_method: None | str | Unset = UNSET
    """ Cách xác định nguồn """





    def to_dict(self) -> dict[str, Any]:
        channel: None | str | Unset
        if isinstance(self.channel, Unset):
            channel = UNSET
        else:
            channel = self.channel

        utm_source: None | str | Unset
        if isinstance(self.utm_source, Unset):
            utm_source = UNSET
        else:
            utm_source = self.utm_source

        utm_medium: None | str | Unset
        if isinstance(self.utm_medium, Unset):
            utm_medium = UNSET
        else:
            utm_medium = self.utm_medium

        utm_campaign: None | str | Unset
        if isinstance(self.utm_campaign, Unset):
            utm_campaign = UNSET
        else:
            utm_campaign = self.utm_campaign

        utm_term: None | str | Unset
        if isinstance(self.utm_term, Unset):
            utm_term = UNSET
        else:
            utm_term = self.utm_term

        utm_content: None | str | Unset
        if isinstance(self.utm_content, Unset):
            utm_content = UNSET
        else:
            utm_content = self.utm_content

        ad_platform: None | str | Unset
        if isinstance(self.ad_platform, Unset):
            ad_platform = UNSET
        else:
            ad_platform = self.ad_platform

        ad_id: None | str | Unset
        if isinstance(self.ad_id, Unset):
            ad_id = UNSET
        else:
            ad_id = self.ad_id

        adset_id: None | str | Unset
        if isinstance(self.adset_id, Unset):
            adset_id = UNSET
        else:
            adset_id = self.adset_id

        ad_campaign_id: None | str | Unset
        if isinstance(self.ad_campaign_id, Unset):
            ad_campaign_id = UNSET
        else:
            ad_campaign_id = self.ad_campaign_id

        landing_url: None | str | Unset
        if isinstance(self.landing_url, Unset):
            landing_url = UNSET
        else:
            landing_url = self.landing_url

        referrer_url: None | str | Unset
        if isinstance(self.referrer_url, Unset):
            referrer_url = UNSET
        else:
            referrer_url = self.referrer_url

        has_utm_attribution = self.has_utm_attribution

        has_ad_attribution = self.has_ad_attribution

        captured_at: str | Unset = UNSET
        if not isinstance(self.captured_at, Unset):
            captured_at = self.captured_at.isoformat()

        ad_name: None | str | Unset
        if isinstance(self.ad_name, Unset):
            ad_name = UNSET
        else:
            ad_name = self.ad_name

        adset_name: None | str | Unset
        if isinstance(self.adset_name, Unset):
            adset_name = UNSET
        else:
            adset_name = self.adset_name

        ad_campaign_name: None | str | Unset
        if isinstance(self.ad_campaign_name, Unset):
            ad_campaign_name = UNSET
        else:
            ad_campaign_name = self.ad_campaign_name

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

        ad_post_id: None | str | Unset
        if isinstance(self.ad_post_id, Unset):
            ad_post_id = UNSET
        else:
            ad_post_id = self.ad_post_id

        attribution_method: None | str | Unset
        if isinstance(self.attribution_method, Unset):
            attribution_method = UNSET
        else:
            attribution_method = self.attribution_method


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if channel is not UNSET:
            field_dict["channel"] = channel
        if utm_source is not UNSET:
            field_dict["utmSource"] = utm_source
        if utm_medium is not UNSET:
            field_dict["utmMedium"] = utm_medium
        if utm_campaign is not UNSET:
            field_dict["utmCampaign"] = utm_campaign
        if utm_term is not UNSET:
            field_dict["utmTerm"] = utm_term
        if utm_content is not UNSET:
            field_dict["utmContent"] = utm_content
        if ad_platform is not UNSET:
            field_dict["adPlatform"] = ad_platform
        if ad_id is not UNSET:
            field_dict["adId"] = ad_id
        if adset_id is not UNSET:
            field_dict["adsetId"] = adset_id
        if ad_campaign_id is not UNSET:
            field_dict["adCampaignId"] = ad_campaign_id
        if landing_url is not UNSET:
            field_dict["landingUrl"] = landing_url
        if referrer_url is not UNSET:
            field_dict["referrerUrl"] = referrer_url
        if has_utm_attribution is not UNSET:
            field_dict["hasUtmAttribution"] = has_utm_attribution
        if has_ad_attribution is not UNSET:
            field_dict["hasAdAttribution"] = has_ad_attribution
        if captured_at is not UNSET:
            field_dict["capturedAt"] = captured_at
        if ad_name is not UNSET:
            field_dict["adName"] = ad_name
        if adset_name is not UNSET:
            field_dict["adsetName"] = adset_name
        if ad_campaign_name is not UNSET:
            field_dict["adCampaignName"] = ad_campaign_name
        if ad_title is not UNSET:
            field_dict["adTitle"] = ad_title
        if ad_photo_url is not UNSET:
            field_dict["adPhotoUrl"] = ad_photo_url
        if ad_post_id is not UNSET:
            field_dict["adPostId"] = ad_post_id
        if attribution_method is not UNSET:
            field_dict["attributionMethod"] = attribution_method

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_channel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel = _parse_channel(d.pop("channel", UNSET))


        def _parse_utm_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        utm_source = _parse_utm_source(d.pop("utmSource", UNSET))


        def _parse_utm_medium(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        utm_medium = _parse_utm_medium(d.pop("utmMedium", UNSET))


        def _parse_utm_campaign(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        utm_campaign = _parse_utm_campaign(d.pop("utmCampaign", UNSET))


        def _parse_utm_term(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        utm_term = _parse_utm_term(d.pop("utmTerm", UNSET))


        def _parse_utm_content(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        utm_content = _parse_utm_content(d.pop("utmContent", UNSET))


        def _parse_ad_platform(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_platform = _parse_ad_platform(d.pop("adPlatform", UNSET))


        def _parse_ad_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_id = _parse_ad_id(d.pop("adId", UNSET))


        def _parse_adset_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        adset_id = _parse_adset_id(d.pop("adsetId", UNSET))


        def _parse_ad_campaign_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_campaign_id = _parse_ad_campaign_id(d.pop("adCampaignId", UNSET))


        def _parse_landing_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        landing_url = _parse_landing_url(d.pop("landingUrl", UNSET))


        def _parse_referrer_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        referrer_url = _parse_referrer_url(d.pop("referrerUrl", UNSET))


        has_utm_attribution = d.pop("hasUtmAttribution", UNSET)

        has_ad_attribution = d.pop("hasAdAttribution", UNSET)

        _captured_at = d.pop("capturedAt", UNSET)
        captured_at: datetime.datetime | Unset
        if isinstance(_captured_at,  Unset):
            captured_at = UNSET
        else:
            captured_at = datetime.datetime.fromisoformat(_captured_at)




        def _parse_ad_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_name = _parse_ad_name(d.pop("adName", UNSET))


        def _parse_adset_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        adset_name = _parse_adset_name(d.pop("adsetName", UNSET))


        def _parse_ad_campaign_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_campaign_name = _parse_ad_campaign_name(d.pop("adCampaignName", UNSET))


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


        def _parse_ad_post_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ad_post_id = _parse_ad_post_id(d.pop("adPostId", UNSET))


        def _parse_attribution_method(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        attribution_method = _parse_attribution_method(d.pop("attributionMethod", UNSET))


        conversation_attribution_dto = cls(
            channel=channel,
            utm_source=utm_source,
            utm_medium=utm_medium,
            utm_campaign=utm_campaign,
            utm_term=utm_term,
            utm_content=utm_content,
            ad_platform=ad_platform,
            ad_id=ad_id,
            adset_id=adset_id,
            ad_campaign_id=ad_campaign_id,
            landing_url=landing_url,
            referrer_url=referrer_url,
            has_utm_attribution=has_utm_attribution,
            has_ad_attribution=has_ad_attribution,
            captured_at=captured_at,
            ad_name=ad_name,
            adset_name=adset_name,
            ad_campaign_name=ad_campaign_name,
            ad_title=ad_title,
            ad_photo_url=ad_photo_url,
            ad_post_id=ad_post_id,
            attribution_method=attribution_method,
        )

        return conversation_attribution_dto

