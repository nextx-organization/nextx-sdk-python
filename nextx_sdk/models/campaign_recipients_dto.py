from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.campaign_recipient_breakdown_dto import CampaignRecipientBreakdownDto
  from ..models.paged_result_of_campaign_recipient_dto import PagedResultOfCampaignRecipientDto





T = TypeVar("T", bound="CampaignRecipientsDto")



@_attrs_define
class CampaignRecipientsDto:
    

    breakdown: CampaignRecipientBreakdownDto | Unset = UNSET
    recipients: PagedResultOfCampaignRecipientDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.campaign_recipient_breakdown_dto import CampaignRecipientBreakdownDto # noqa: PLC0415
        from ..models.paged_result_of_campaign_recipient_dto import PagedResultOfCampaignRecipientDto # noqa: PLC0415
        breakdown: dict[str, Any] | Unset = UNSET
        if not isinstance(self.breakdown, Unset):
            breakdown = self.breakdown.to_dict()

        recipients: dict[str, Any] | Unset = UNSET
        if not isinstance(self.recipients, Unset):
            recipients = self.recipients.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if breakdown is not UNSET:
            field_dict["breakdown"] = breakdown
        if recipients is not UNSET:
            field_dict["recipients"] = recipients

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campaign_recipient_breakdown_dto import CampaignRecipientBreakdownDto # noqa: PLC0415
        from ..models.paged_result_of_campaign_recipient_dto import PagedResultOfCampaignRecipientDto # noqa: PLC0415
        d = dict(src_dict)
        _breakdown = d.pop("breakdown", UNSET)
        breakdown: CampaignRecipientBreakdownDto | Unset
        if isinstance(_breakdown,  Unset):
            breakdown = UNSET
        else:
            breakdown = CampaignRecipientBreakdownDto.from_dict(_breakdown)




        _recipients = d.pop("recipients", UNSET)
        recipients: PagedResultOfCampaignRecipientDto | Unset
        if isinstance(_recipients,  Unset):
            recipients = UNSET
        else:
            recipients = PagedResultOfCampaignRecipientDto.from_dict(_recipients)




        campaign_recipients_dto = cls(
            breakdown=breakdown,
            recipients=recipients,
        )

        return campaign_recipients_dto

