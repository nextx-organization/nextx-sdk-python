from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CreateTrackingLinkRequest")



@_attrs_define
class CreateTrackingLinkRequest:
    

    name: None | str
    """ Tên """
    platform: None | str
    """ Nền tảng quảng cáo """
    destination_type: None | str
    """ Nơi khách được đưa tới: `WebForm`, `ChatSite`, `Messenger`, `Other` """
    is_paid: bool | Unset = UNSET
    """ Là quảng cáo trả tiền """
    destination_ref_id: None | Unset | UUID = UNSET
    """ Id nơi khách được đưa tới, ví dụ id biểu mẫu """
    destination_url: None | str | Unset = UNSET
    """ Đường dẫn đích """
    content_name: None | str | Unset = UNSET
    """ Tên nội dung quảng cáo, tương ứng `utm_content` """
    term_name: None | str | Unset = UNSET
    """ Từ khoá quảng cáo, tương ứng `utm_term` """
    budget: float | None | Unset = UNSET
    """ Ngân sách, VND """
    medium_override: None | str | Unset = UNSET
    """ Giá trị `utm_medium` tự đặt """





    def to_dict(self) -> dict[str, Any]:
        name: None | str
        name = self.name

        platform: None | str
        platform = self.platform

        destination_type: None | str
        destination_type = self.destination_type

        is_paid = self.is_paid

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

        budget: float | None | Unset
        if isinstance(self.budget, Unset):
            budget = UNSET
        else:
            budget = self.budget

        medium_override: None | str | Unset
        if isinstance(self.medium_override, Unset):
            medium_override = UNSET
        else:
            medium_override = self.medium_override


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "platform": platform,
            "destinationType": destination_type,
        })
        if is_paid is not UNSET:
            field_dict["isPaid"] = is_paid
        if destination_ref_id is not UNSET:
            field_dict["destinationRefId"] = destination_ref_id
        if destination_url is not UNSET:
            field_dict["destinationUrl"] = destination_url
        if content_name is not UNSET:
            field_dict["contentName"] = content_name
        if term_name is not UNSET:
            field_dict["termName"] = term_name
        if budget is not UNSET:
            field_dict["budget"] = budget
        if medium_override is not UNSET:
            field_dict["mediumOverride"] = medium_override

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_platform(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        platform = _parse_platform(d.pop("platform"))


        def _parse_destination_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        destination_type = _parse_destination_type(d.pop("destinationType"))


        is_paid = d.pop("isPaid", UNSET)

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


        def _parse_budget(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        budget = _parse_budget(d.pop("budget", UNSET))


        def _parse_medium_override(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        medium_override = _parse_medium_override(d.pop("mediumOverride", UNSET))


        create_tracking_link_request = cls(
            name=name,
            platform=platform,
            destination_type=destination_type,
            is_paid=is_paid,
            destination_ref_id=destination_ref_id,
            destination_url=destination_url,
            content_name=content_name,
            term_name=term_name,
            budget=budget,
            medium_override=medium_override,
        )

        return create_tracking_link_request

