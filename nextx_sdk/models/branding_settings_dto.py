from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="BrandingSettingsDto")



@_attrs_define
class BrandingSettingsDto:
    

    logo_url: None | str | Unset = UNSET
    primary_color: None | str | Unset = UNSET
    secondary_color: None | str | Unset = UNSET
    default_footer: None | str | Unset = UNSET
    email_signature: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        logo_url: None | str | Unset
        if isinstance(self.logo_url, Unset):
            logo_url = UNSET
        else:
            logo_url = self.logo_url

        primary_color: None | str | Unset
        if isinstance(self.primary_color, Unset):
            primary_color = UNSET
        else:
            primary_color = self.primary_color

        secondary_color: None | str | Unset
        if isinstance(self.secondary_color, Unset):
            secondary_color = UNSET
        else:
            secondary_color = self.secondary_color

        default_footer: None | str | Unset
        if isinstance(self.default_footer, Unset):
            default_footer = UNSET
        else:
            default_footer = self.default_footer

        email_signature: None | str | Unset
        if isinstance(self.email_signature, Unset):
            email_signature = UNSET
        else:
            email_signature = self.email_signature


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if logo_url is not UNSET:
            field_dict["logoUrl"] = logo_url
        if primary_color is not UNSET:
            field_dict["primaryColor"] = primary_color
        if secondary_color is not UNSET:
            field_dict["secondaryColor"] = secondary_color
        if default_footer is not UNSET:
            field_dict["defaultFooter"] = default_footer
        if email_signature is not UNSET:
            field_dict["emailSignature"] = email_signature

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo_url = _parse_logo_url(d.pop("logoUrl", UNSET))


        def _parse_primary_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        primary_color = _parse_primary_color(d.pop("primaryColor", UNSET))


        def _parse_secondary_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        secondary_color = _parse_secondary_color(d.pop("secondaryColor", UNSET))


        def _parse_default_footer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_footer = _parse_default_footer(d.pop("defaultFooter", UNSET))


        def _parse_email_signature(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email_signature = _parse_email_signature(d.pop("emailSignature", UNSET))


        branding_settings_dto = cls(
            logo_url=logo_url,
            primary_color=primary_color,
            secondary_color=secondary_color,
            default_footer=default_footer,
            email_signature=email_signature,
        )

        return branding_settings_dto

