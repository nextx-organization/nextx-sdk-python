from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="FormsBySourceDto")



@_attrs_define
class FormsBySourceDto:
    

    utm_source: None | str | Unset = UNSET
    """ Giá trị `utm_source` """
    utm_medium: None | str | Unset = UNSET
    """ Giá trị `utm_medium` """
    utm_campaign: None | str | Unset = UNSET
    """ Giá trị `utm_campaign` """
    submits: int | Unset = UNSET
    """ Số lượt gửi """
    matched_crm: int | Unset = UNSET
    """ Số vào được CRM """





    def to_dict(self) -> dict[str, Any]:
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

        submits = self.submits

        matched_crm = self.matched_crm


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if utm_source is not UNSET:
            field_dict["utmSource"] = utm_source
        if utm_medium is not UNSET:
            field_dict["utmMedium"] = utm_medium
        if utm_campaign is not UNSET:
            field_dict["utmCampaign"] = utm_campaign
        if submits is not UNSET:
            field_dict["submits"] = submits
        if matched_crm is not UNSET:
            field_dict["matchedCrm"] = matched_crm

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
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


        submits = d.pop("submits", UNSET)

        matched_crm = d.pop("matchedCrm", UNSET)

        forms_by_source_dto = cls(
            utm_source=utm_source,
            utm_medium=utm_medium,
            utm_campaign=utm_campaign,
            submits=submits,
            matched_crm=matched_crm,
        )

        return forms_by_source_dto

