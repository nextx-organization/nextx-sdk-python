from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_outlet_request_rank import check_update_outlet_request_rank
from ..models.update_outlet_request_rank import UpdateOutletRequestRank
from ..models.update_outlet_request_tier import check_update_outlet_request_tier
from ..models.update_outlet_request_tier import UpdateOutletRequestTier
from ..models.update_outlet_request_visit_frequency import check_update_outlet_request_visit_frequency
from ..models.update_outlet_request_visit_frequency import UpdateOutletRequestVisitFrequency
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="UpdateOutletRequest")



@_attrs_define
class UpdateOutletRequest:
    

    outlet_name: None | str | Unset = UNSET
    """ Tên điểm bán """
    channel_code: None | str | Unset = UNSET
    """ Mã kênh bán """
    gps_lat: float | None | Unset = UNSET
    """ Vĩ độ """
    gps_lng: float | None | Unset = UNSET
    """ Kinh độ """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    zone_id: None | Unset | UUID = UNSET
    """ Id khu vực """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    visit_frequency: UpdateOutletRequestVisitFrequency | Unset = UNSET
    """ Tần suất ghé điểm bán """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    tier: UpdateOutletRequestTier | Unset = UNSET
    """ Hạng """
    rank: UpdateOutletRequestRank | Unset = UNSET
    """ Xếp loại điểm bán: `Standard` hoặc `VIP` """
    owner_name: None | str | Unset = UNSET
    """ Tên chủ điểm bán """
    owner_phone: None | str | Unset = UNSET
    """ Số điện thoại chủ """
    owner_email: None | str | Unset = UNSET
    """ Email chủ điểm bán """
    tax_code: None | str | Unset = UNSET
    """ Mã số thuế """
    care_status_id: None | Unset | UUID = UNSET
    """ Id trạng thái chăm sóc điểm bán """





    def to_dict(self) -> dict[str, Any]:
        outlet_name: None | str | Unset
        if isinstance(self.outlet_name, Unset):
            outlet_name = UNSET
        else:
            outlet_name = self.outlet_name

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

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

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

        visit_frequency: str | Unset = UNSET
        if not isinstance(self.visit_frequency, Unset):
            visit_frequency = self.visit_frequency


        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        tier: str | Unset = UNSET
        if not isinstance(self.tier, Unset):
            tier = self.tier


        rank: str | Unset = UNSET
        if not isinstance(self.rank, Unset):
            rank = self.rank


        owner_name: None | str | Unset
        if isinstance(self.owner_name, Unset):
            owner_name = UNSET
        else:
            owner_name = self.owner_name

        owner_phone: None | str | Unset
        if isinstance(self.owner_phone, Unset):
            owner_phone = UNSET
        else:
            owner_phone = self.owner_phone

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

        care_status_id: None | str | Unset
        if isinstance(self.care_status_id, Unset):
            care_status_id = UNSET
        elif isinstance(self.care_status_id, UUID):
            care_status_id = str(self.care_status_id)
        else:
            care_status_id = self.care_status_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if outlet_name is not UNSET:
            field_dict["outletName"] = outlet_name
        if channel_code is not UNSET:
            field_dict["channelCode"] = channel_code
        if gps_lat is not UNSET:
            field_dict["gpsLat"] = gps_lat
        if gps_lng is not UNSET:
            field_dict["gpsLng"] = gps_lng
        if address is not UNSET:
            field_dict["address"] = address
        if zone_id is not UNSET:
            field_dict["zoneId"] = zone_id
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if visit_frequency is not UNSET:
            field_dict["visitFrequency"] = visit_frequency
        if notes is not UNSET:
            field_dict["notes"] = notes
        if tier is not UNSET:
            field_dict["tier"] = tier
        if rank is not UNSET:
            field_dict["rank"] = rank
        if owner_name is not UNSET:
            field_dict["ownerName"] = owner_name
        if owner_phone is not UNSET:
            field_dict["ownerPhone"] = owner_phone
        if owner_email is not UNSET:
            field_dict["ownerEmail"] = owner_email
        if tax_code is not UNSET:
            field_dict["taxCode"] = tax_code
        if care_status_id is not UNSET:
            field_dict["careStatusId"] = care_status_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_outlet_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        outlet_name = _parse_outlet_name(d.pop("outletName", UNSET))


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


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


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


        _visit_frequency = d.pop("visitFrequency", UNSET)
        visit_frequency: UpdateOutletRequestVisitFrequency | Unset
        if isinstance(_visit_frequency,  Unset):
            visit_frequency = UNSET
        else:
            visit_frequency = check_update_outlet_request_visit_frequency(_visit_frequency)




        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        _tier = d.pop("tier", UNSET)
        tier: UpdateOutletRequestTier | Unset
        if isinstance(_tier,  Unset):
            tier = UNSET
        else:
            tier = check_update_outlet_request_tier(_tier)




        _rank = d.pop("rank", UNSET)
        rank: UpdateOutletRequestRank | Unset
        if isinstance(_rank,  Unset):
            rank = UNSET
        else:
            rank = check_update_outlet_request_rank(_rank)




        def _parse_owner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_name = _parse_owner_name(d.pop("ownerName", UNSET))


        def _parse_owner_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_phone = _parse_owner_phone(d.pop("ownerPhone", UNSET))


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


        update_outlet_request = cls(
            outlet_name=outlet_name,
            channel_code=channel_code,
            gps_lat=gps_lat,
            gps_lng=gps_lng,
            address=address,
            zone_id=zone_id,
            branch_id=branch_id,
            visit_frequency=visit_frequency,
            notes=notes,
            tier=tier,
            rank=rank,
            owner_name=owner_name,
            owner_phone=owner_phone,
            owner_email=owner_email,
            tax_code=tax_code,
            care_status_id=care_status_id,
        )

        return update_outlet_request

