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






T = TypeVar("T", bound="CustomerAddressDto")



@_attrs_define
class CustomerAddressDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    customer_id: UUID | Unset = UNSET
    """ Id khách hàng trong Bán hàng """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    receiver_name: None | str | Unset = UNSET
    """ Tên người nhận """
    receiver_phone: None | str | Unset = UNSET
    """ Số điện thoại người nhận """
    address_line: None | str | Unset = UNSET
    """ Số nhà, tên đường """
    province: None | str | Unset = UNSET
    """ Tỉnh, thành """
    province_code: None | str | Unset = UNSET
    """ Mã tỉnh, thành """
    district: None | str | Unset = UNSET
    """ Quận, huyện cũ """
    district_code: None | str | Unset = UNSET
    """ Mã quận, huyện cũ """
    ward: None | str | Unset = UNSET
    """ Phường, xã """
    ward_code: None | str | Unset = UNSET
    """ Mã phường, xã """
    address_level: int | Unset = UNSET
    """ Số cấp địa chỉ: `2` là tỉnh và xã, `3` là tỉnh, huyện và xã """
    is_default: bool | Unset = UNSET
    """ Là mặc định """
    is_outdated: bool | Unset = UNSET
    """ `true` khi địa chỉ theo đơn vị hành chính cũ """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    province_2_level: None | str | Unset = UNSET
    """ Tỉnh theo địa chỉ 2 cấp """
    province_code_2_level: None | str | Unset = UNSET
    """ Mã tỉnh, thành theo địa giới mới """
    ward_2_level: None | str | Unset = UNSET
    """ Xã, phường theo địa chỉ 2 cấp """
    ward_code_2_level: None | str | Unset = UNSET
    """ Mã phường, xã theo địa giới mới """
    latitude: float | None | Unset = UNSET
    """ Vĩ độ """
    longitude: float | None | Unset = UNSET
    """ Kinh độ """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        customer_id: str | Unset = UNSET
        if not isinstance(self.customer_id, Unset):
            customer_id = str(self.customer_id)

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        receiver_name: None | str | Unset
        if isinstance(self.receiver_name, Unset):
            receiver_name = UNSET
        else:
            receiver_name = self.receiver_name

        receiver_phone: None | str | Unset
        if isinstance(self.receiver_phone, Unset):
            receiver_phone = UNSET
        else:
            receiver_phone = self.receiver_phone

        address_line: None | str | Unset
        if isinstance(self.address_line, Unset):
            address_line = UNSET
        else:
            address_line = self.address_line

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

        ward_code: None | str | Unset
        if isinstance(self.ward_code, Unset):
            ward_code = UNSET
        else:
            ward_code = self.ward_code

        address_level = self.address_level

        is_default = self.is_default

        is_outdated = self.is_outdated

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        province_2_level: None | str | Unset
        if isinstance(self.province_2_level, Unset):
            province_2_level = UNSET
        else:
            province_2_level = self.province_2_level

        province_code_2_level: None | str | Unset
        if isinstance(self.province_code_2_level, Unset):
            province_code_2_level = UNSET
        else:
            province_code_2_level = self.province_code_2_level

        ward_2_level: None | str | Unset
        if isinstance(self.ward_2_level, Unset):
            ward_2_level = UNSET
        else:
            ward_2_level = self.ward_2_level

        ward_code_2_level: None | str | Unset
        if isinstance(self.ward_code_2_level, Unset):
            ward_code_2_level = UNSET
        else:
            ward_code_2_level = self.ward_code_2_level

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id
        if label is not UNSET:
            field_dict["label"] = label
        if receiver_name is not UNSET:
            field_dict["receiverName"] = receiver_name
        if receiver_phone is not UNSET:
            field_dict["receiverPhone"] = receiver_phone
        if address_line is not UNSET:
            field_dict["addressLine"] = address_line
        if province is not UNSET:
            field_dict["province"] = province
        if province_code is not UNSET:
            field_dict["provinceCode"] = province_code
        if district is not UNSET:
            field_dict["district"] = district
        if district_code is not UNSET:
            field_dict["districtCode"] = district_code
        if ward is not UNSET:
            field_dict["ward"] = ward
        if ward_code is not UNSET:
            field_dict["wardCode"] = ward_code
        if address_level is not UNSET:
            field_dict["addressLevel"] = address_level
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default
        if is_outdated is not UNSET:
            field_dict["isOutdated"] = is_outdated
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if province_2_level is not UNSET:
            field_dict["province2Level"] = province_2_level
        if province_code_2_level is not UNSET:
            field_dict["provinceCode2Level"] = province_code_2_level
        if ward_2_level is not UNSET:
            field_dict["ward2Level"] = ward_2_level
        if ward_code_2_level is not UNSET:
            field_dict["wardCode2Level"] = ward_code_2_level
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude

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




        _customer_id = d.pop("customerId", UNSET)
        customer_id: UUID | Unset
        if isinstance(_customer_id,  Unset):
            customer_id = UNSET
        else:
            customer_id = UUID(_customer_id)




        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        def _parse_receiver_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receiver_name = _parse_receiver_name(d.pop("receiverName", UNSET))


        def _parse_receiver_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receiver_phone = _parse_receiver_phone(d.pop("receiverPhone", UNSET))


        def _parse_address_line(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address_line = _parse_address_line(d.pop("addressLine", UNSET))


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


        def _parse_ward_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ward_code = _parse_ward_code(d.pop("wardCode", UNSET))


        address_level = d.pop("addressLevel", UNSET)

        is_default = d.pop("isDefault", UNSET)

        is_outdated = d.pop("isOutdated", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_province_2_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        province_2_level = _parse_province_2_level(d.pop("province2Level", UNSET))


        def _parse_province_code_2_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        province_code_2_level = _parse_province_code_2_level(d.pop("provinceCode2Level", UNSET))


        def _parse_ward_2_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ward_2_level = _parse_ward_2_level(d.pop("ward2Level", UNSET))


        def _parse_ward_code_2_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ward_code_2_level = _parse_ward_code_2_level(d.pop("wardCode2Level", UNSET))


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


        customer_address_dto = cls(
            id=id,
            customer_id=customer_id,
            label=label,
            receiver_name=receiver_name,
            receiver_phone=receiver_phone,
            address_line=address_line,
            province=province,
            province_code=province_code,
            district=district,
            district_code=district_code,
            ward=ward,
            ward_code=ward_code,
            address_level=address_level,
            is_default=is_default,
            is_outdated=is_outdated,
            created_at=created_at,
            province_2_level=province_2_level,
            province_code_2_level=province_code_2_level,
            ward_2_level=ward_2_level,
            ward_code_2_level=ward_code_2_level,
            latitude=latitude,
            longitude=longitude,
        )

        return customer_address_dto

