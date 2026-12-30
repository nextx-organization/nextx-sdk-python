from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="OccupancyRowDto")



@_attrs_define
class OccupancyRowDto:
    

    key: None | str | Unset = UNSET
    """ Id loại phòng, ngày hoặc thứ (`0` là chủ nhật), tuỳ `by` """
    available: int | Unset = UNSET
    """ Số đêm phòng bán được """
    sold: int | Unset = UNSET
    """ Số lượt phòng đã bán """
    occupied: int | Unset = UNSET
    """ Số phòng có khách """
    occupancy: float | Unset = UNSET
    """ Công suất phòng """
    revenue: float | Unset = UNSET
    """ Doanh thu, VND """
    adr: float | Unset = UNSET
    """ Giá phòng bình quân, VND """
    broken: int | Unset = UNSET
    """ Số phòng hỏng """





    def to_dict(self) -> dict[str, Any]:
        key: None | str | Unset
        if isinstance(self.key, Unset):
            key = UNSET
        else:
            key = self.key

        available = self.available

        sold = self.sold

        occupied = self.occupied

        occupancy = self.occupancy

        revenue = self.revenue

        adr = self.adr

        broken = self.broken


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if key is not UNSET:
            field_dict["key"] = key
        if available is not UNSET:
            field_dict["available"] = available
        if sold is not UNSET:
            field_dict["sold"] = sold
        if occupied is not UNSET:
            field_dict["occupied"] = occupied
        if occupancy is not UNSET:
            field_dict["occupancy"] = occupancy
        if revenue is not UNSET:
            field_dict["revenue"] = revenue
        if adr is not UNSET:
            field_dict["adr"] = adr
        if broken is not UNSET:
            field_dict["broken"] = broken

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key = _parse_key(d.pop("key", UNSET))


        available = d.pop("available", UNSET)

        sold = d.pop("sold", UNSET)

        occupied = d.pop("occupied", UNSET)

        occupancy = d.pop("occupancy", UNSET)

        revenue = d.pop("revenue", UNSET)

        adr = d.pop("adr", UNSET)

        broken = d.pop("broken", UNSET)

        occupancy_row_dto = cls(
            key=key,
            available=available,
            sold=sold,
            occupied=occupied,
            occupancy=occupancy,
            revenue=revenue,
            adr=adr,
            broken=broken,
        )

        return occupancy_row_dto

