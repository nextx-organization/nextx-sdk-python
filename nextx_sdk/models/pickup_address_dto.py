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






T = TypeVar("T", bound="PickupAddressDto")



@_attrs_define
class PickupAddressDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    province: None | str | Unset = UNSET
    """ Tỉnh, thành """
    province_code: None | str | Unset = UNSET
    """ Mã tỉnh, thành """
    is_default: bool | Unset = UNSET
    """ Là mặc định """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    district: None | str | Unset = UNSET
    """ Quận, huyện cũ """
    district_code: None | str | Unset = UNSET
    """ Mã quận, huyện cũ """
    ward: None | str | Unset = UNSET
    """ Phường, xã """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    ward_code: None | str | Unset = UNSET
    """ Mã phường, xã """
    latitude: float | None | Unset = UNSET
    """ Vĩ độ """
    longitude: float | None | Unset = UNSET
    """ Kinh độ """
    has_coordinates: bool | Unset = UNSET
    """ Đã có toạ độ """
    receiving_branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh nhận hàng trả """
    ghtk_pick_address_id: None | str | Unset = UNSET
    """ Mã địa chỉ lấy hàng bên Giao Hàng Tiết Kiệm """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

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

        province: None | str | Unset
        if isinstance(self.province, Unset):
            province = UNSET
        else:
            province = self.province

        province_code: None | str | Unset
        if isinstance(self.province_code, Unset):
            province_code = UNSET
        else:
            province_code = self.province_code

        is_default = self.is_default

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        district: None | str | Unset
        if isinstance(self.district, Unset):
            district = UNSET
        else:
            district = self.district

        district_code: None | str | Unset
        if isinstance(self.district_code, Unset):
            district_code = UNSET
        else:
            district_code = self.district_code

        ward: None | str | Unset
        if isinstance(self.ward, Unset):
            ward = UNSET
        else:
            ward = self.ward

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        ward_code: None | str | Unset
        if isinstance(self.ward_code, Unset):
            ward_code = UNSET
        else:
            ward_code = self.ward_code

        latitude: float | None | Unset
        if isinstance(self.latitude, Unset):
            latitude = UNSET
        else:
            latitude = self.latitude

        longitude: float | None | Unset
        if isinstance(self.longitude, Unset):
            longitude = UNSET
        else:
            longitude = self.longitude

        has_coordinates = self.has_coordinates

        receiving_branch_id: None | str | Unset
        if isinstance(self.receiving_branch_id, Unset):
            receiving_branch_id = UNSET
        elif isinstance(self.receiving_branch_id, UUID):
            receiving_branch_id = str(self.receiving_branch_id)
        else:
            receiving_branch_id = self.receiving_branch_id

        ghtk_pick_address_id: None | str | Unset
        if isinstance(self.ghtk_pick_address_id, Unset):
            ghtk_pick_address_id = UNSET
        else:
            ghtk_pick_address_id = self.ghtk_pick_address_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if label is not UNSET:
            field_dict["label"] = label
        if phone is not UNSET:
            field_dict["phone"] = phone
        if address is not UNSET:
            field_dict["address"] = address
        if province is not UNSET:
            field_dict["province"] = province
        if province_code is not UNSET:
            field_dict["provinceCode"] = province_code
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if district is not UNSET:
            field_dict["district"] = district
        if district_code is not UNSET:
            field_dict["districtCode"] = district_code
        if ward is not UNSET:
            field_dict["ward"] = ward
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if ward_code is not UNSET:
            field_dict["wardCode"] = ward_code
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if has_coordinates is not UNSET:
            field_dict["hasCoordinates"] = has_coordinates
        if receiving_branch_id is not UNSET:
            field_dict["receivingBranchId"] = receiving_branch_id
        if ghtk_pick_address_id is not UNSET:
            field_dict["ghtkPickAddressId"] = ghtk_pick_address_id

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




        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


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


        def _parse_province(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        province = _parse_province(d.pop("province", UNSET))


        def _parse_province_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        province_code = _parse_province_code(d.pop("provinceCode", UNSET))


        is_default = d.pop("isDefault", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_district(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        district = _parse_district(d.pop("district", UNSET))


        def _parse_district_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        district_code = _parse_district_code(d.pop("districtCode", UNSET))


        def _parse_ward(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ward = _parse_ward(d.pop("ward", UNSET))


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


        def _parse_ward_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ward_code = _parse_ward_code(d.pop("wardCode", UNSET))


        def _parse_latitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        latitude = _parse_latitude(d.pop("latitude", UNSET))


        def _parse_longitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        longitude = _parse_longitude(d.pop("longitude", UNSET))


        has_coordinates = d.pop("hasCoordinates", UNSET)

        def _parse_receiving_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                receiving_branch_id_type_0 = UUID(data)



                return receiving_branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        receiving_branch_id = _parse_receiving_branch_id(d.pop("receivingBranchId", UNSET))


        def _parse_ghtk_pick_address_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ghtk_pick_address_id = _parse_ghtk_pick_address_id(d.pop("ghtkPickAddressId", UNSET))


        pickup_address_dto = cls(
            id=id,
            label=label,
            phone=phone,
            address=address,
            province=province,
            province_code=province_code,
            is_default=is_default,
            created_at=created_at,
            district=district,
            district_code=district_code,
            ward=ward,
            branch_id=branch_id,
            ward_code=ward_code,
            latitude=latitude,
            longitude=longitude,
            has_coordinates=has_coordinates,
            receiving_branch_id=receiving_branch_id,
            ghtk_pick_address_id=ghtk_pick_address_id,
        )

        return pickup_address_dto

