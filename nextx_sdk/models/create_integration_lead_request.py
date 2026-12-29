from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.create_integration_lead_request_custom_fields_type_0 import CreateIntegrationLeadRequestCustomFieldsType0
  from ..models.integration_utm_request import IntegrationUtmRequest





T = TypeVar("T", bound="CreateIntegrationLeadRequest")



@_attrs_define
class CreateIntegrationLeadRequest:
    

    full_name: None | str
    """ Họ và tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    source: None | str | Unset = UNSET
    """ Nguồn """
    external_id: None | str | Unset = UNSET
    """ Id bản ghi bên hệ thống của bạn; dùng để tránh tạo trùng """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    owner_id: None | Unset | UUID = UNSET
    """ Id người phụ trách """
    custom_fields: CreateIntegrationLeadRequestCustomFieldsType0 | None | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    city: None | str | Unset = UNSET
    """ Tỉnh hoặc thành phố """
    ward: None | str | Unset = UNSET
    """ Phường, xã """
    dob: None | str | Unset = UNSET
    """ Ngày sinh """
    gender: None | str | Unset = UNSET
    """ Giới tính """
    job_title: None | str | Unset = UNSET
    """ Chức danh """
    company_name: None | str | Unset = UNSET
    """ Tên công ty """
    created_at: None | str | Unset = UNSET
    """ Thời điểm tạo """
    branch_code: None | str | Unset = UNSET
    """ Mã chi nhánh """
    referral_code: None | str | Unset = UNSET
    """ Mã giới thiệu """
    utm: IntegrationUtmRequest | Unset = UNSET
    landing_url: None | str | Unset = UNSET
    """ Trang khách vào đầu tiên """
    referrer_url: None | str | Unset = UNSET
    """ Trang trước khi khách vào """
    idempotency_key: None | str | Unset = UNSET
    """ Mã chống trùng bạn tự đặt; gửi lại cùng mã thì không tạo bản ghi mới """





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_integration_lead_request_custom_fields_type_0 import CreateIntegrationLeadRequestCustomFieldsType0 # noqa: PLC0415
        from ..models.integration_utm_request import IntegrationUtmRequest # noqa: PLC0415
        full_name: None | str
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

        external_id: None | str | Unset
        if isinstance(self.external_id, Unset):
            external_id = UNSET
        else:
            external_id = self.external_id

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        owner_id: None | str | Unset
        if isinstance(self.owner_id, Unset):
            owner_id = UNSET
        elif isinstance(self.owner_id, UUID):
            owner_id = str(self.owner_id)
        else:
            owner_id = self.owner_id

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, CreateIntegrationLeadRequestCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        city: None | str | Unset
        if isinstance(self.city, Unset):
            city = UNSET
        else:
            city = self.city

        ward: None | str | Unset
        if isinstance(self.ward, Unset):
            ward = UNSET
        else:
            ward = self.ward

        dob: None | str | Unset
        if isinstance(self.dob, Unset):
            dob = UNSET
        else:
            dob = self.dob

        gender: None | str | Unset
        if isinstance(self.gender, Unset):
            gender = UNSET
        else:
            gender = self.gender

        job_title: None | str | Unset
        if isinstance(self.job_title, Unset):
            job_title = UNSET
        else:
            job_title = self.job_title

        company_name: None | str | Unset
        if isinstance(self.company_name, Unset):
            company_name = UNSET
        else:
            company_name = self.company_name

        created_at: None | str | Unset
        if isinstance(self.created_at, Unset):
            created_at = UNSET
        else:
            created_at = self.created_at

        branch_code: None | str | Unset
        if isinstance(self.branch_code, Unset):
            branch_code = UNSET
        else:
            branch_code = self.branch_code

        referral_code: None | str | Unset
        if isinstance(self.referral_code, Unset):
            referral_code = UNSET
        else:
            referral_code = self.referral_code

        utm: dict[str, Any] | Unset = UNSET
        if not isinstance(self.utm, Unset):
            utm = self.utm.to_dict()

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

        idempotency_key: None | str | Unset
        if isinstance(self.idempotency_key, Unset):
            idempotency_key = UNSET
        else:
            idempotency_key = self.idempotency_key


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "fullName": full_name,
        })
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if source is not UNSET:
            field_dict["source"] = source
        if external_id is not UNSET:
            field_dict["externalId"] = external_id
        if note is not UNSET:
            field_dict["note"] = note
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if address is not UNSET:
            field_dict["address"] = address
        if city is not UNSET:
            field_dict["city"] = city
        if ward is not UNSET:
            field_dict["ward"] = ward
        if dob is not UNSET:
            field_dict["dob"] = dob
        if gender is not UNSET:
            field_dict["gender"] = gender
        if job_title is not UNSET:
            field_dict["jobTitle"] = job_title
        if company_name is not UNSET:
            field_dict["companyName"] = company_name
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if branch_code is not UNSET:
            field_dict["branchCode"] = branch_code
        if referral_code is not UNSET:
            field_dict["referralCode"] = referral_code
        if utm is not UNSET:
            field_dict["utm"] = utm
        if landing_url is not UNSET:
            field_dict["landingUrl"] = landing_url
        if referrer_url is not UNSET:
            field_dict["referrerUrl"] = referrer_url
        if idempotency_key is not UNSET:
            field_dict["idempotencyKey"] = idempotency_key

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_integration_lead_request_custom_fields_type_0 import CreateIntegrationLeadRequestCustomFieldsType0 # noqa: PLC0415
        from ..models.integration_utm_request import IntegrationUtmRequest # noqa: PLC0415
        d = dict(src_dict)
        def _parse_full_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        full_name = _parse_full_name(d.pop("fullName"))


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


        def _parse_external_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        external_id = _parse_external_id(d.pop("externalId", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_owner_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_id_type_0 = UUID(data)



                return owner_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        owner_id = _parse_owner_id(d.pop("ownerId", UNSET))


        def _parse_custom_fields(data: object) -> CreateIntegrationLeadRequestCustomFieldsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = CreateIntegrationLeadRequestCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CreateIntegrationLeadRequestCustomFieldsType0 | None | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        def _parse_city(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        city = _parse_city(d.pop("city", UNSET))


        def _parse_ward(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ward = _parse_ward(d.pop("ward", UNSET))


        def _parse_dob(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dob = _parse_dob(d.pop("dob", UNSET))


        def _parse_gender(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gender = _parse_gender(d.pop("gender", UNSET))


        def _parse_job_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_title = _parse_job_title(d.pop("jobTitle", UNSET))


        def _parse_company_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_name = _parse_company_name(d.pop("companyName", UNSET))


        def _parse_created_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        created_at = _parse_created_at(d.pop("createdAt", UNSET))


        def _parse_branch_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        branch_code = _parse_branch_code(d.pop("branchCode", UNSET))


        def _parse_referral_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        referral_code = _parse_referral_code(d.pop("referralCode", UNSET))


        _utm = d.pop("utm", UNSET)
        utm: IntegrationUtmRequest | Unset
        if isinstance(_utm,  Unset):
            utm = UNSET
        else:
            utm = IntegrationUtmRequest.from_dict(_utm)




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


        def _parse_idempotency_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        idempotency_key = _parse_idempotency_key(d.pop("idempotencyKey", UNSET))


        create_integration_lead_request = cls(
            full_name=full_name,
            phone=phone,
            email=email,
            source=source,
            external_id=external_id,
            note=note,
            owner_id=owner_id,
            custom_fields=custom_fields,
            address=address,
            city=city,
            ward=ward,
            dob=dob,
            gender=gender,
            job_title=job_title,
            company_name=company_name,
            created_at=created_at,
            branch_code=branch_code,
            referral_code=referral_code,
            utm=utm,
            landing_url=landing_url,
            referrer_url=referrer_url,
            idempotency_key=idempotency_key,
        )

        return create_integration_lead_request

