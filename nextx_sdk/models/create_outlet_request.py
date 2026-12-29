from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.create_outlet_request_rank import check_create_outlet_request_rank
from ..models.create_outlet_request_rank import CreateOutletRequestRank
from ..models.create_outlet_request_tier import check_create_outlet_request_tier
from ..models.create_outlet_request_tier import CreateOutletRequestTier
from ..models.create_outlet_request_visit_frequency import check_create_outlet_request_visit_frequency
from ..models.create_outlet_request_visit_frequency import CreateOutletRequestVisitFrequency
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CreateOutletRequest")



@_attrs_define
class CreateOutletRequest:
    

    outlet_name: None | str
    """ Tên điểm bán """
    owner_name: None | str | Unset = UNSET
    """ Tên chủ điểm bán """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    channel_code: None | str | Unset = UNSET
    """ Mã kênh bán """
    gps_lat: float | None | Unset = UNSET
    """ Vĩ độ """
    gps_lng: float | None | Unset = UNSET
    """ Kinh độ """
    zone_id: None | Unset | UUID = UNSET
    """ Id khu vực """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    crm_contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM. Bắt buộc khi xác nhận gắn khách có sẵn mà có nhiều khách trùng số. """
    visit_frequency: CreateOutletRequestVisitFrequency | Unset = UNSET
    """ Tần suất ghé điểm bán """
    tier: CreateOutletRequestTier | Unset = UNSET
    """ Hạng """
    rank: CreateOutletRequestRank | Unset = UNSET
    """ Xếp loại điểm bán: `Standard` hoặc `VIP` """
    owner_email: None | str | Unset = UNSET
    """ Email chủ điểm bán """
    tax_code: None | str | Unset = UNSET
    """ Mã số thuế """
    photo_keys: list[str] | None | Unset = UNSET
    """ Khoá các ảnh đã tải lên """
    is_prospect: bool | Unset = UNSET
    """ Là điểm bán tiềm năng, chưa mua hàng """
    care_status_id: None | Unset | UUID = UNSET
    """ Id trạng thái chăm sóc điểm bán """
    confirm_link_existing_contact: bool | None | Unset = UNSET
    """ `true` để đồng ý gắn vào khách đã có trong CRM """
    force_new_contact: bool | Unset = UNSET
    """ `true` để luôn tạo khách mới dù trùng số """





    def to_dict(self) -> dict[str, Any]:
        outlet_name: None | str
        outlet_name = self.outlet_name

        owner_name: None | str | Unset
        if isinstance(self.owner_name, Unset):
            owner_name = UNSET
        else:
            owner_name = self.owner_name

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        channel_code: None | str | Unset
        if isinstance(self.channel_code, Unset):
            channel_code = UNSET
        else:
            channel_code = self.channel_code

        gps_lat: float | None | Unset
        if isinstance(self.gps_lat, Unset):
            gps_lat = UNSET
        else:
            gps_lat = self.gps_lat

        gps_lng: float | None | Unset
        if isinstance(self.gps_lng, Unset):
            gps_lng = UNSET
        else:
            gps_lng = self.gps_lng

        zone_id: None | str | Unset
        if isinstance(self.zone_id, Unset):
            zone_id = UNSET
        elif isinstance(self.zone_id, UUID):
            zone_id = str(self.zone_id)
        else:
            zone_id = self.zone_id

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        crm_contact_id: None | str | Unset
        if isinstance(self.crm_contact_id, Unset):
            crm_contact_id = UNSET
        elif isinstance(self.crm_contact_id, UUID):
            crm_contact_id = str(self.crm_contact_id)
        else:
            crm_contact_id = self.crm_contact_id

        visit_frequency: str | Unset = UNSET
        if not isinstance(self.visit_frequency, Unset):
            visit_frequency = self.visit_frequency


        tier: str | Unset = UNSET
        if not isinstance(self.tier, Unset):
            tier = self.tier


        rank: str | Unset = UNSET
        if not isinstance(self.rank, Unset):
            rank = self.rank


        owner_email: None | str | Unset
        if isinstance(self.owner_email, Unset):
            owner_email = UNSET
        else:
            owner_email = self.owner_email

        tax_code: None | str | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        else:
            tax_code = self.tax_code

        photo_keys: list[str] | None | Unset
        if isinstance(self.photo_keys, Unset):
            photo_keys = UNSET
        elif isinstance(self.photo_keys, list):
            photo_keys = self.photo_keys


        else:
            photo_keys = self.photo_keys

        is_prospect = self.is_prospect

        care_status_id: None | str | Unset
        if isinstance(self.care_status_id, Unset):
            care_status_id = UNSET
        elif isinstance(self.care_status_id, UUID):
            care_status_id = str(self.care_status_id)
        else:
            care_status_id = self.care_status_id

        confirm_link_existing_contact: bool | None | Unset
        if isinstance(self.confirm_link_existing_contact, Unset):
            confirm_link_existing_contact = UNSET
        else:
            confirm_link_existing_contact = self.confirm_link_existing_contact

        force_new_contact = self.force_new_contact


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "outletName": outlet_name,
        })
        if owner_name is not UNSET:
            field_dict["ownerName"] = owner_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if address is not UNSET:
            field_dict["address"] = address
        if channel_code is not UNSET:
            field_dict["channelCode"] = channel_code
        if gps_lat is not UNSET:
            field_dict["gpsLat"] = gps_lat
        if gps_lng is not UNSET:
            field_dict["gpsLng"] = gps_lng
        if zone_id is not UNSET:
            field_dict["zoneId"] = zone_id
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if visit_frequency is not UNSET:
            field_dict["visitFrequency"] = visit_frequency
        if tier is not UNSET:
            field_dict["tier"] = tier
        if rank is not UNSET:
            field_dict["rank"] = rank
        if owner_email is not UNSET:
            field_dict["ownerEmail"] = owner_email
        if tax_code is not UNSET:
            field_dict["taxCode"] = tax_code
        if photo_keys is not UNSET:
            field_dict["photoKeys"] = photo_keys
        if is_prospect is not UNSET:
            field_dict["isProspect"] = is_prospect
        if care_status_id is not UNSET:
            field_dict["careStatusId"] = care_status_id
        if confirm_link_existing_contact is not UNSET:
            field_dict["confirmLinkExistingContact"] = confirm_link_existing_contact
        if force_new_contact is not UNSET:
            field_dict["forceNewContact"] = force_new_contact

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_outlet_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        outlet_name = _parse_outlet_name(d.pop("outletName"))


        def _parse_owner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_name = _parse_owner_name(d.pop("ownerName", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        def _parse_channel_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        channel_code = _parse_channel_code(d.pop("channelCode", UNSET))


        def _parse_gps_lat(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        gps_lat = _parse_gps_lat(d.pop("gpsLat", UNSET))


        def _parse_gps_lng(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        gps_lng = _parse_gps_lng(d.pop("gpsLng", UNSET))


        def _parse_zone_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                zone_id_type_0 = UUID(data)



                return zone_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        zone_id = _parse_zone_id(d.pop("zoneId", UNSET))


        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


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


        _visit_frequency = d.pop("visitFrequency", UNSET)
        visit_frequency: CreateOutletRequestVisitFrequency | Unset
        if isinstance(_visit_frequency,  Unset):
            visit_frequency = UNSET
        else:
            visit_frequency = check_create_outlet_request_visit_frequency(_visit_frequency)




        _tier = d.pop("tier", UNSET)
        tier: CreateOutletRequestTier | Unset
        if isinstance(_tier,  Unset):
            tier = UNSET
        else:
            tier = check_create_outlet_request_tier(_tier)




        _rank = d.pop("rank", UNSET)
        rank: CreateOutletRequestRank | Unset
        if isinstance(_rank,  Unset):
            rank = UNSET
        else:
            rank = check_create_outlet_request_rank(_rank)




        def _parse_owner_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_email = _parse_owner_email(d.pop("ownerEmail", UNSET))


        def _parse_tax_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_code = _parse_tax_code(d.pop("taxCode", UNSET))


        def _parse_photo_keys(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                photo_keys_type_0 = cast(list[str], data)

                return photo_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        photo_keys = _parse_photo_keys(d.pop("photoKeys", UNSET))


        is_prospect = d.pop("isProspect", UNSET)

        def _parse_care_status_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                care_status_id_type_0 = UUID(data)



                return care_status_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        care_status_id = _parse_care_status_id(d.pop("careStatusId", UNSET))


        def _parse_confirm_link_existing_contact(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        confirm_link_existing_contact = _parse_confirm_link_existing_contact(d.pop("confirmLinkExistingContact", UNSET))


        force_new_contact = d.pop("forceNewContact", UNSET)

        create_outlet_request = cls(
            outlet_name=outlet_name,
            owner_name=owner_name,
            phone=phone,
            address=address,
            channel_code=channel_code,
            gps_lat=gps_lat,
            gps_lng=gps_lng,
            zone_id=zone_id,
            branch_id=branch_id,
            crm_contact_id=crm_contact_id,
            visit_frequency=visit_frequency,
            tier=tier,
            rank=rank,
            owner_email=owner_email,
            tax_code=tax_code,
            photo_keys=photo_keys,
            is_prospect=is_prospect,
            care_status_id=care_status_id,
            confirm_link_existing_contact=confirm_link_existing_contact,
            force_new_contact=force_new_contact,
        )

        return create_outlet_request

