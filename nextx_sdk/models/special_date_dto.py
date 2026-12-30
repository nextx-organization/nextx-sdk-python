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






T = TypeVar("T", bound="SpecialDateDto")



@_attrs_define
class SpecialDateDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    date: datetime.date | Unset = UNSET
    """ Ngày """
    name: None | str | Unset = UNSET
    """ Tên """
    mode: None | str | Unset = UNSET
    """ Cách tính giá: `Multiplier` nhân hệ số, `FixedPrice` một giá mỗi giờ """
    multiplier: float | None | Unset = UNSET
    """ Hệ số nhân giá, có khi `mode` là `Multiplier` """
    price_per_hour: float | None | Unset = UNSET
    """ Giá mỗi giờ, VND, có khi `mode` là `FixedPrice` """
    sport_type_id: None | Unset | UUID = UNSET
    """ Id môn thể thao """
    sport_type_name: None | str | Unset = UNSET
    """ Tên môn thể thao """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    is_active: bool | Unset = UNSET
    """ Đang dùng """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        mode: None | str | Unset
        if isinstance(self.mode, Unset):
            mode = UNSET
        else:
            mode = self.mode

        multiplier: float | None | Unset
        if isinstance(self.multiplier, Unset):
            multiplier = UNSET
        else:
            multiplier = self.multiplier

        price_per_hour: float | None | Unset
        if isinstance(self.price_per_hour, Unset):
            price_per_hour = UNSET
        else:
            price_per_hour = self.price_per_hour

        sport_type_id: None | str | Unset
        if isinstance(self.sport_type_id, Unset):
            sport_type_id = UNSET
        elif isinstance(self.sport_type_id, UUID):
            sport_type_id = str(self.sport_type_id)
        else:
            sport_type_id = self.sport_type_id

        sport_type_name: None | str | Unset
        if isinstance(self.sport_type_name, Unset):
            sport_type_name = UNSET
        else:
            sport_type_name = self.sport_type_name

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        is_active = self.is_active


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if date is not UNSET:
            field_dict["date"] = date
        if name is not UNSET:
            field_dict["name"] = name
        if mode is not UNSET:
            field_dict["mode"] = mode
        if multiplier is not UNSET:
            field_dict["multiplier"] = multiplier
        if price_per_hour is not UNSET:
            field_dict["pricePerHour"] = price_per_hour
        if sport_type_id is not UNSET:
            field_dict["sportTypeId"] = sport_type_id
        if sport_type_name is not UNSET:
            field_dict["sportTypeName"] = sport_type_name
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if is_active is not UNSET:
            field_dict["isActive"] = is_active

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




        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = datetime.date.fromisoformat(_date)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        mode = _parse_mode(d.pop("mode", UNSET))


        def _parse_multiplier(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        multiplier = _parse_multiplier(d.pop("multiplier", UNSET))


        def _parse_price_per_hour(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_per_hour = _parse_price_per_hour(d.pop("pricePerHour", UNSET))


        def _parse_sport_type_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sport_type_id_type_0 = UUID(data)



                return sport_type_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        sport_type_id = _parse_sport_type_id(d.pop("sportTypeId", UNSET))


        def _parse_sport_type_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sport_type_name = _parse_sport_type_name(d.pop("sportTypeName", UNSET))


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


        is_active = d.pop("isActive", UNSET)

        special_date_dto = cls(
            id=id,
            date=date,
            name=name,
            mode=mode,
            multiplier=multiplier,
            price_per_hour=price_per_hour,
            sport_type_id=sport_type_id,
            sport_type_name=sport_type_name,
            branch_id=branch_id,
            is_active=is_active,
        )

        return special_date_dto

