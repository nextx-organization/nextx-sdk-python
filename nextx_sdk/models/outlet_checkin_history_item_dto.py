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






T = TypeVar("T", bound="OutletCheckinHistoryItemDto")



@_attrs_define
class OutletCheckinHistoryItemDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    employee_code: None | str | Unset = UNSET
    """ Mã nhân viên """
    employee_name: None | str | Unset = UNSET
    """ Tên nhân viên """
    route_id: None | Unset | UUID = UNSET
    """ Id tuyến """
    checkin_at: datetime.datetime | Unset = UNSET
    """ Thời điểm ghé """
    checkout_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm rời """
    distance_from_outlet: float | None | Unset = UNSET
    """ Khoảng cách tới điểm bán, mét """
    is_valid: bool | Unset = UNSET
    """ Lượt hợp lệ """
    invalid_reason: None | str | Unset = UNSET
    """ Lý do không hợp lệ """
    photo_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """
    photo_urls: list[str] | None | Unset = UNSET
    """ Đường dẫn các ảnh """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

        employee_code: None | str | Unset
        if isinstance(self.employee_code, Unset):
            employee_code = UNSET
        else:
            employee_code = self.employee_code

        employee_name: None | str | Unset
        if isinstance(self.employee_name, Unset):
            employee_name = UNSET
        else:
            employee_name = self.employee_name

        route_id: None | str | Unset
        if isinstance(self.route_id, Unset):
            route_id = UNSET
        elif isinstance(self.route_id, UUID):
            route_id = str(self.route_id)
        else:
            route_id = self.route_id

        checkin_at: str | Unset = UNSET
        if not isinstance(self.checkin_at, Unset):
            checkin_at = self.checkin_at.isoformat()

        checkout_at: None | str | Unset
        if isinstance(self.checkout_at, Unset):
            checkout_at = UNSET
        elif isinstance(self.checkout_at, datetime.datetime):
            checkout_at = self.checkout_at.isoformat()
        else:
            checkout_at = self.checkout_at

        distance_from_outlet: float | None | Unset
        if isinstance(self.distance_from_outlet, Unset):
            distance_from_outlet = UNSET
        else:
            distance_from_outlet = self.distance_from_outlet

        is_valid = self.is_valid

        invalid_reason: None | str | Unset
        if isinstance(self.invalid_reason, Unset):
            invalid_reason = UNSET
        else:
            invalid_reason = self.invalid_reason

        photo_url: None | str | Unset
        if isinstance(self.photo_url, Unset):
            photo_url = UNSET
        else:
            photo_url = self.photo_url

        photo_urls: list[str] | None | Unset
        if isinstance(self.photo_urls, Unset):
            photo_urls = UNSET
        elif isinstance(self.photo_urls, list):
            photo_urls = self.photo_urls


        else:
            photo_urls = self.photo_urls


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if employee_code is not UNSET:
            field_dict["employeeCode"] = employee_code
        if employee_name is not UNSET:
            field_dict["employeeName"] = employee_name
        if route_id is not UNSET:
            field_dict["routeId"] = route_id
        if checkin_at is not UNSET:
            field_dict["checkinAt"] = checkin_at
        if checkout_at is not UNSET:
            field_dict["checkoutAt"] = checkout_at
        if distance_from_outlet is not UNSET:
            field_dict["distanceFromOutlet"] = distance_from_outlet
        if is_valid is not UNSET:
            field_dict["isValid"] = is_valid
        if invalid_reason is not UNSET:
            field_dict["invalidReason"] = invalid_reason
        if photo_url is not UNSET:
            field_dict["photoUrl"] = photo_url
        if photo_urls is not UNSET:
            field_dict["photoUrls"] = photo_urls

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




        _employee_id = d.pop("employeeId", UNSET)
        employee_id: UUID | Unset
        if isinstance(_employee_id,  Unset):
            employee_id = UNSET
        else:
            employee_id = UUID(_employee_id)




        def _parse_employee_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_code = _parse_employee_code(d.pop("employeeCode", UNSET))


        def _parse_employee_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        employee_name = _parse_employee_name(d.pop("employeeName", UNSET))


        def _parse_route_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                route_id_type_0 = UUID(data)



                return route_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        route_id = _parse_route_id(d.pop("routeId", UNSET))


        _checkin_at = d.pop("checkinAt", UNSET)
        checkin_at: datetime.datetime | Unset
        if isinstance(_checkin_at,  Unset):
            checkin_at = UNSET
        else:
            checkin_at = datetime.datetime.fromisoformat(_checkin_at)




        def _parse_checkout_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                checkout_at_type_0 = datetime.datetime.fromisoformat(data)



                return checkout_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        checkout_at = _parse_checkout_at(d.pop("checkoutAt", UNSET))


        def _parse_distance_from_outlet(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        distance_from_outlet = _parse_distance_from_outlet(d.pop("distanceFromOutlet", UNSET))


        is_valid = d.pop("isValid", UNSET)

        def _parse_invalid_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invalid_reason = _parse_invalid_reason(d.pop("invalidReason", UNSET))


        def _parse_photo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        photo_url = _parse_photo_url(d.pop("photoUrl", UNSET))


        def _parse_photo_urls(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                photo_urls_type_0 = cast(list[str], data)

                return photo_urls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        photo_urls = _parse_photo_urls(d.pop("photoUrls", UNSET))


        outlet_checkin_history_item_dto = cls(
            id=id,
            employee_id=employee_id,
            employee_code=employee_code,
            employee_name=employee_name,
            route_id=route_id,
            checkin_at=checkin_at,
            checkout_at=checkout_at,
            distance_from_outlet=distance_from_outlet,
            is_valid=is_valid,
            invalid_reason=invalid_reason,
            photo_url=photo_url,
            photo_urls=photo_urls,
        )

        return outlet_checkin_history_item_dto

