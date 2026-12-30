from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CampaignRecipientDto")



@_attrs_define
class CampaignRecipientDto:
    

    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    source: None | str | Unset = UNSET
    """ Lấy từ đâu: thêm tay hay nhóm khách """
    campaign_member_id: None | Unset | UUID = UNSET
    """ Id thành viên chiến dịch, `null` khi lấy từ nhóm khách """





    def to_dict(self) -> dict[str, Any]:
        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        campaign_member_id: None | str | Unset
        if isinstance(self.campaign_member_id, Unset):
            campaign_member_id = UNSET
        elif isinstance(self.campaign_member_id, UUID):
            campaign_member_id = str(self.campaign_member_id)
        else:
            campaign_member_id = self.campaign_member_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if full_name is not UNSET:
            field_dict["fullName"] = full_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if source is not UNSET:
            field_dict["source"] = source
        if campaign_member_id is not UNSET:
            field_dict["campaignMemberId"] = campaign_member_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("fullName", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_campaign_member_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                campaign_member_id_type_0 = UUID(data)



                return campaign_member_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        campaign_member_id = _parse_campaign_member_id(d.pop("campaignMemberId", UNSET))


        campaign_recipient_dto = cls(
            contact_id=contact_id,
            full_name=full_name,
            phone=phone,
            email=email,
            source=source,
            campaign_member_id=campaign_member_id,
        )

        return campaign_recipient_dto

