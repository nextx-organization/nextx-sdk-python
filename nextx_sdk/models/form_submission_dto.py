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






T = TypeVar("T", bound="FormSubmissionDto")



@_attrs_define
class FormSubmissionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    crm_contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    data: None | str | Unset = UNSET
    """ Dữ liệu """
    ip_address: None | str | Unset = UNSET
    """ Địa chỉ IP """
    submitted_at: datetime.datetime | Unset = UNSET
    """ Gửi lúc """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    crm_sync_status: None | str | Unset = UNSET
    """ Trạng thái đưa vào CRM """
    crm_sync_error: None | str | Unset = UNSET
    """ Lỗi khi đưa vào CRM """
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
    referrer: None | str | Unset = UNSET
    """ Trang trước đó """
    page_url: None | str | Unset = UNSET
    """ Trang chứa biểu mẫu """
    submitter_email: None | str | Unset = UNSET
    """ Email người gửi """
    is_test: bool | Unset = UNSET
    """ Là bản thử """
    channel: None | str | Unset = UNSET
    """ Kênh """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        crm_contact_id: None | str | Unset
        if isinstance(self.crm_contact_id, Unset):
            crm_contact_id = UNSET
        elif isinstance(self.crm_contact_id, UUID):
            crm_contact_id = str(self.crm_contact_id)
        else:
            crm_contact_id = self.crm_contact_id

        data: None | str | Unset
        if isinstance(self.data, Unset):
            data = UNSET
        else:
            data = self.data

        ip_address: None | str | Unset
        if isinstance(self.ip_address, Unset):
            ip_address = UNSET
        else:
            ip_address = self.ip_address

        submitted_at: str | Unset = UNSET
        if not isinstance(self.submitted_at, Unset):
            submitted_at = self.submitted_at.isoformat()

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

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

        crm_sync_status: None | str | Unset
        if isinstance(self.crm_sync_status, Unset):
            crm_sync_status = UNSET
        else:
            crm_sync_status = self.crm_sync_status

        crm_sync_error: None | str | Unset
        if isinstance(self.crm_sync_error, Unset):
            crm_sync_error = UNSET
        else:
            crm_sync_error = self.crm_sync_error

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

        referrer: None | str | Unset
        if isinstance(self.referrer, Unset):
            referrer = UNSET
        else:
            referrer = self.referrer

        page_url: None | str | Unset
        if isinstance(self.page_url, Unset):
            page_url = UNSET
        else:
            page_url = self.page_url

        submitter_email: None | str | Unset
        if isinstance(self.submitter_email, Unset):
            submitter_email = UNSET
        else:
            submitter_email = self.submitter_email

        is_test = self.is_test

        channel: None | str | Unset
        if isinstance(self.channel, Unset):
            channel = UNSET
        else:
            channel = self.channel


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if data is not UNSET:
            field_dict["data"] = data
        if ip_address is not UNSET:
            field_dict["ipAddress"] = ip_address
        if submitted_at is not UNSET:
            field_dict["submittedAt"] = submitted_at
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if crm_sync_status is not UNSET:
            field_dict["crmSyncStatus"] = crm_sync_status
        if crm_sync_error is not UNSET:
            field_dict["crmSyncError"] = crm_sync_error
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
        if referrer is not UNSET:
            field_dict["referrer"] = referrer
        if page_url is not UNSET:
            field_dict["pageUrl"] = page_url
        if submitter_email is not UNSET:
            field_dict["submitterEmail"] = submitter_email
        if is_test is not UNSET:
            field_dict["isTest"] = is_test
        if channel is not UNSET:
            field_dict["channel"] = channel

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




        def _parse_crm_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                crm_contact_id_type_0 = UUID(data)



                return crm_contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        crm_contact_id = _parse_crm_contact_id(d.pop("crmContactId", UNSET))


        def _parse_data(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        data = _parse_data(d.pop("data", UNSET))


        def _parse_ip_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ip_address = _parse_ip_address(d.pop("ipAddress", UNSET))


        _submitted_at = d.pop("submittedAt", UNSET)
        submitted_at: datetime.datetime | Unset
        if isinstance(_submitted_at,  Unset):
            submitted_at = UNSET
        else:
            submitted_at = datetime.datetime.fromisoformat(_submitted_at)




        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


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


        def _parse_crm_sync_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crm_sync_status = _parse_crm_sync_status(d.pop("crmSyncStatus", UNSET))


        def _parse_crm_sync_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crm_sync_error = _parse_crm_sync_error(d.pop("crmSyncError", UNSET))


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


        def _parse_referrer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        referrer = _parse_referrer(d.pop("referrer", UNSET))


        def _parse_page_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        page_url = _parse_page_url(d.pop("pageUrl", UNSET))


        def _parse_submitter_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        submitter_email = _parse_submitter_email(d.pop("submitterEmail", UNSET))


        is_test = d.pop("isTest", UNSET)

        def _parse_channel(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel = _parse_channel(d.pop("channel", UNSET))


        form_submission_dto = cls(
            id=id,
            crm_contact_id=crm_contact_id,
            data=data,
            ip_address=ip_address,
            submitted_at=submitted_at,
            contact_name=contact_name,
            phone=phone,
            email=email,
            crm_sync_status=crm_sync_status,
            crm_sync_error=crm_sync_error,
            utm_source=utm_source,
            utm_medium=utm_medium,
            utm_campaign=utm_campaign,
            utm_term=utm_term,
            utm_content=utm_content,
            referrer=referrer,
            page_url=page_url,
            submitter_email=submitter_email,
            is_test=is_test,
            channel=channel,
        )

        return form_submission_dto

