from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="BagStoragePriceDto")



@_attrs_define
class BagStoragePriceDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    price_per_month: float | Unset = UNSET
    """ Giá mỗi tháng, VND """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    price_before_vat: float | Unset = UNSET
    """ Giá trước thuế, VND """
    is_vat_included: bool | Unset = UNSET
    """ Giá đã gồm thuế chưa """
    duration_months: int | None | Unset = UNSET
    """ Thời hạn, tháng """
    duration_days: int | None | Unset = UNSET
    """ Thời hạn, ngày """
    has_duration: bool | Unset = UNSET
    """ Gói đã khai thời hạn chưa """
    service_group_id: None | Unset | UUID = UNSET
    """ Id nhóm dịch vụ """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        price_per_month = self.price_per_month

        vat_percent: float | None | Unset
        if isinstance(self.vat_percent, Unset):
            vat_percent = UNSET
        else:
            vat_percent = self.vat_percent

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        is_active = self.is_active

        price_before_vat = self.price_before_vat

        is_vat_included = self.is_vat_included

        duration_months: int | None | Unset
        if isinstance(self.duration_months, Unset):
            duration_months = UNSET
        else:
            duration_months = self.duration_months

        duration_days: int | None | Unset
        if isinstance(self.duration_days, Unset):
            duration_days = UNSET
        else:
            duration_days = self.duration_days

        has_duration = self.has_duration

        service_group_id: None | str | Unset
        if isinstance(self.service_group_id, Unset):
            service_group_id = UNSET
        elif isinstance(self.service_group_id, UUID):
            service_group_id = str(self.service_group_id)
        else:
            service_group_id = self.service_group_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if price_per_month is not UNSET:
            field_dict["pricePerMonth"] = price_per_month
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if note is not UNSET:
            field_dict["note"] = note
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if price_before_vat is not UNSET:
            field_dict["priceBeforeVat"] = price_before_vat
        if is_vat_included is not UNSET:
            field_dict["isVatIncluded"] = is_vat_included
        if duration_months is not UNSET:
            field_dict["durationMonths"] = duration_months
        if duration_days is not UNSET:
            field_dict["durationDays"] = duration_days
        if has_duration is not UNSET:
            field_dict["hasDuration"] = has_duration
        if service_group_id is not UNSET:
            field_dict["serviceGroupId"] = service_group_id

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




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        price_per_month = d.pop("pricePerMonth", UNSET)

        def _parse_vat_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_percent = _parse_vat_percent(d.pop("vatPercent", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        is_active = d.pop("isActive", UNSET)

        price_before_vat = d.pop("priceBeforeVat", UNSET)

        is_vat_included = d.pop("isVatIncluded", UNSET)

        def _parse_duration_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_months = _parse_duration_months(d.pop("durationMonths", UNSET))


        def _parse_duration_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_days = _parse_duration_days(d.pop("durationDays", UNSET))


        has_duration = d.pop("hasDuration", UNSET)

        def _parse_service_group_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_group_id_type_0 = UUID(data)



                return service_group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        service_group_id = _parse_service_group_id(d.pop("serviceGroupId", UNSET))


        bag_storage_price_dto = cls(
            id=id,
            code=code,
            name=name,
            price_per_month=price_per_month,
            vat_percent=vat_percent,
            note=note,
            is_active=is_active,
            price_before_vat=price_before_vat,
            is_vat_included=is_vat_included,
            duration_months=duration_months,
            duration_days=duration_days,
            has_duration=has_duration,
            service_group_id=service_group_id,
        )

        return bag_storage_price_dto

