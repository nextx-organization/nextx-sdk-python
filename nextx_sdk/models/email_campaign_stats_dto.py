from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.top_link_dto import TopLinkDto





T = TypeVar("T", bound="EmailCampaignStatsDto")



@_attrs_define
class EmailCampaignStatsDto:
    

    sent: int | Unset = UNSET
    """ Số đã gửi """
    delivered: int | Unset = UNSET
    """ Số đã tới nơi """
    bounced: int | Unset = UNSET
    """ Số bị trả lại """
    opens_unique: int | Unset = UNSET
    """ Số người đã mở """
    opens_total: int | Unset = UNSET
    """ Tổng lượt mở """
    clicks_unique: int | Unset = UNSET
    """ Số người đã bấm """
    clicks_total: int | Unset = UNSET
    """ Tổng lượt bấm """
    unsubscribes: int | Unset = UNSET
    """ Số huỷ đăng ký """
    spam_reports: int | Unset = UNSET
    """ Số bị báo thư rác """
    revenue: float | Unset = UNSET
    """ Doanh thu, VND """
    top_links: list[TopLinkDto] | None | Unset = UNSET
    """ Các đường dẫn được bấm nhiều """





    def to_dict(self) -> dict[str, Any]:
        from ..models.top_link_dto import TopLinkDto # noqa: PLC0415
        sent = self.sent

        delivered = self.delivered

        bounced = self.bounced

        opens_unique = self.opens_unique

        opens_total = self.opens_total

        clicks_unique = self.clicks_unique

        clicks_total = self.clicks_total

        unsubscribes = self.unsubscribes

        spam_reports = self.spam_reports

        revenue = self.revenue

        top_links: list[dict[str, Any]] | None | Unset
        if isinstance(self.top_links, Unset):
            top_links = UNSET
        elif isinstance(self.top_links, list):
            top_links = []
            for top_links_type_0_item_data in self.top_links:
                top_links_type_0_item = top_links_type_0_item_data.to_dict()
                top_links.append(top_links_type_0_item)


        else:
            top_links = self.top_links


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if sent is not UNSET:
            field_dict["sent"] = sent
        if delivered is not UNSET:
            field_dict["delivered"] = delivered
        if bounced is not UNSET:
            field_dict["bounced"] = bounced
        if opens_unique is not UNSET:
            field_dict["opensUnique"] = opens_unique
        if opens_total is not UNSET:
            field_dict["opensTotal"] = opens_total
        if clicks_unique is not UNSET:
            field_dict["clicksUnique"] = clicks_unique
        if clicks_total is not UNSET:
            field_dict["clicksTotal"] = clicks_total
        if unsubscribes is not UNSET:
            field_dict["unsubscribes"] = unsubscribes
        if spam_reports is not UNSET:
            field_dict["spamReports"] = spam_reports
        if revenue is not UNSET:
            field_dict["revenue"] = revenue
        if top_links is not UNSET:
            field_dict["topLinks"] = top_links

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.top_link_dto import TopLinkDto # noqa: PLC0415
        d = dict(src_dict)
        sent = d.pop("sent", UNSET)

        delivered = d.pop("delivered", UNSET)

        bounced = d.pop("bounced", UNSET)

        opens_unique = d.pop("opensUnique", UNSET)

        opens_total = d.pop("opensTotal", UNSET)

        clicks_unique = d.pop("clicksUnique", UNSET)

        clicks_total = d.pop("clicksTotal", UNSET)

        unsubscribes = d.pop("unsubscribes", UNSET)

        spam_reports = d.pop("spamReports", UNSET)

        revenue = d.pop("revenue", UNSET)

        def _parse_top_links(data: object) -> list[TopLinkDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                top_links_type_0 = []
                _top_links_type_0 = data
                for top_links_type_0_item_data in (_top_links_type_0):
                    top_links_type_0_item = TopLinkDto.from_dict(top_links_type_0_item_data)



                    top_links_type_0.append(top_links_type_0_item)

                return top_links_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TopLinkDto] | None | Unset, data)

        top_links = _parse_top_links(d.pop("topLinks", UNSET))


        email_campaign_stats_dto = cls(
            sent=sent,
            delivered=delivered,
            bounced=bounced,
            opens_unique=opens_unique,
            opens_total=opens_total,
            clicks_unique=clicks_unique,
            clicks_total=clicks_total,
            unsubscribes=unsubscribes,
            spam_reports=spam_reports,
            revenue=revenue,
            top_links=top_links,
        )

        return email_campaign_stats_dto

