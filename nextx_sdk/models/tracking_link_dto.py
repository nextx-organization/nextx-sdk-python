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






T = TypeVar("T", bound="TrackingLinkDto")



@_attrs_define
class TrackingLinkDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    short_url: None | str | Unset = UNSET
    """ Đường dẫn rút gọn """
    full_url: None | str | Unset = UNSET
    """ Đường dẫn đầy đủ """
    name: None | str | Unset = UNSET
    """ Tên """
    campaign_slug: None | str | Unset = UNSET
    """ Mã chiến dịch trong đường dẫn """
    platform: None | str | Unset = UNSET
    """ Nền tảng quảng cáo """
    is_paid: bool | Unset = UNSET
    """ Là quảng cáo trả tiền """
    utm_source: None | str | Unset = UNSET
    """ Giá trị `utm_source` """
    utm_medium: None | str | Unset = UNSET
    """ Giá trị `utm_medium` """
    content_name: None | str | Unset = UNSET
    """ Tên nội dung quảng cáo, tương ứng `utm_content` """
    term_name: None | str | Unset = UNSET
    """ Từ khoá quảng cáo, tương ứng `utm_term` """
    destination_type: None | str | Unset = UNSET
    """ Nơi khách được đưa tới: `WebForm`, `ChatSite`, `Messenger`, `Other` """
    destination_ref_id: None | Unset | UUID = UNSET
    """ Id nơi khách được đưa tới, ví dụ id biểu mẫu """
    destination_url: None | str | Unset = UNSET
    """ Đường dẫn đích """
    can_attribute: bool | Unset = UNSET
    """ Theo dõi được nguồn """
    budget: float | None | Unset = UNSET
    """ Ngân sách, VND """
    clicks_total: int | Unset = UNSET
    """ Tổng lượt bấm """
    clicks30d: int | Unset = UNSET
    """ Lượt bấm trong 30 ngày """
    created_by: UUID | Unset = UNSET
    """ Id người tạo """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        short_url: None | str | Unset
        if isinstance(self.short_url, Unset):
            short_url = UNSET
        else:
            short_url = self.short_url

        full_url: None | str | Unset
        if isinstance(self.full_url, Unset):
            full_url = UNSET
        else:
            full_url = self.full_url

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        campaign_slug: None | str | Unset
        if isinstance(self.campaign_slug, Unset):
            campaign_slug = UNSET
        else:
            campaign_slug = self.campaign_slug

        platform: None | str | Unset
        if isinstance(self.platform, Unset):
            platform = UNSET
        else:
            platform = self.platform

        is_paid = self.is_paid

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

        content_name: None | str | Unset
        if isinstance(self.content_name, Unset):
            content_name = UNSET
        else:
            content_name = self.content_name

        term_name: None | str | Unset
        if isinstance(self.term_name, Unset):
            term_name = UNSET
        else:
            term_name = self.term_name

        destination_type: None | str | Unset
        if isinstance(self.destination_type, Unset):
            destination_type = UNSET
        else:
            destination_type = self.destination_type

        destination_ref_id: None | str | Unset
        if isinstance(self.destination_ref_id, Unset):
            destination_ref_id = UNSET
        elif isinstance(self.destination_ref_id, UUID):
            destination_ref_id = str(self.destination_ref_id)
        else:
            destination_ref_id = self.destination_ref_id

        destination_url: None | str | Unset
        if isinstance(self.destination_url, Unset):
            destination_url = UNSET
        else:
            destination_url = self.destination_url

        can_attribute = self.can_attribute

        budget: float | None | Unset
        if isinstance(self.budget, Unset):
            budget = UNSET
        else:
            budget = self.budget

        clicks_total = self.clicks_total

        clicks30d = self.clicks30d

        created_by: str | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = str(self.created_by)

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if short_url is not UNSET:
            field_dict["shortUrl"] = short_url
        if full_url is not UNSET:
            field_dict["fullUrl"] = full_url
        if name is not UNSET:
            field_dict["name"] = name
        if campaign_slug is not UNSET:
            field_dict["campaignSlug"] = campaign_slug
        if platform is not UNSET:
            field_dict["platform"] = platform
        if is_paid is not UNSET:
            field_dict["isPaid"] = is_paid
        if utm_source is not UNSET:
            field_dict["utmSource"] = utm_source
        if utm_medium is not UNSET:
            field_dict["utmMedium"] = utm_medium
        if content_name is not UNSET:
            field_dict["contentName"] = content_name
        if term_name is not UNSET:
            field_dict["termName"] = term_name
        if destination_type is not UNSET:
            field_dict["destinationType"] = destination_type
        if destination_ref_id is not UNSET:
            field_dict["destinationRefId"] = destination_ref_id
        if destination_url is not UNSET:
            field_dict["destinationUrl"] = destination_url
        if can_attribute is not UNSET:
            field_dict["canAttribute"] = can_attribute
        if budget is not UNSET:
            field_dict["budget"] = budget
        if clicks_total is not UNSET:
            field_dict["clicksTotal"] = clicks_total
        if clicks30d is not UNSET:
            field_dict["clicks30d"] = clicks30d
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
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




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_short_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        short_url = _parse_short_url(d.pop("shortUrl", UNSET))


        def _parse_full_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_url = _parse_full_url(d.pop("fullUrl", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_campaign_slug(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        campaign_slug = _parse_campaign_slug(d.pop("campaignSlug", UNSET))


        def _parse_platform(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        platform = _parse_platform(d.pop("platform", UNSET))


        is_paid = d.pop("isPaid", UNSET)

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


        def _parse_content_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        content_name = _parse_content_name(d.pop("contentName", UNSET))


        def _parse_term_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        term_name = _parse_term_name(d.pop("termName", UNSET))


        def _parse_destination_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        destination_type = _parse_destination_type(d.pop("destinationType", UNSET))


        def _parse_destination_ref_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                destination_ref_id_type_0 = UUID(data)



                return destination_ref_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        destination_ref_id = _parse_destination_ref_id(d.pop("destinationRefId", UNSET))


        def _parse_destination_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        destination_url = _parse_destination_url(d.pop("destinationUrl", UNSET))


        can_attribute = d.pop("canAttribute", UNSET)

        def _parse_budget(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        budget = _parse_budget(d.pop("budget", UNSET))


        clicks_total = d.pop("clicksTotal", UNSET)

        clicks30d = d.pop("clicks30d", UNSET)

        _created_by = d.pop("createdBy", UNSET)
        created_by: UUID | Unset
        if isinstance(_created_by,  Unset):
            created_by = UNSET
        else:
            created_by = UUID(_created_by)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        tracking_link_dto = cls(
            id=id,
            code=code,
            short_url=short_url,
            full_url=full_url,
            name=name,
            campaign_slug=campaign_slug,
            platform=platform,
            is_paid=is_paid,
            utm_source=utm_source,
            utm_medium=utm_medium,
            content_name=content_name,
            term_name=term_name,
            destination_type=destination_type,
            destination_ref_id=destination_ref_id,
            destination_url=destination_url,
            can_attribute=can_attribute,
            budget=budget,
            clicks_total=clicks_total,
            clicks30d=clicks30d,
            created_by=created_by,
            created_at=created_at,
        )

        return tracking_link_dto

