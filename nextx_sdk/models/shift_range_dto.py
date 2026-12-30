from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.shift_range_employee_dto import ShiftRangeEmployeeDto
  from ..models.shift_range_shift_dto import ShiftRangeShiftDto





T = TypeVar("T", bound="ShiftRangeDto")



@_attrs_define
class ShiftRangeDto:
    

    from_: datetime.date | Unset = UNSET
    """ Từ ngày """
    to: datetime.date | Unset = UNSET
    """ Đến ngày """
    items: list[ShiftRangeEmployeeDto] | None | Unset = UNSET
    """ Danh sách các dòng """
    shifts: list[ShiftRangeShiftDto] | None | Unset = UNSET
    """ Các ca """





    def to_dict(self) -> dict[str, Any]:
        from ..models.shift_range_employee_dto import ShiftRangeEmployeeDto # noqa: PLC0415
        from ..models.shift_range_shift_dto import ShiftRangeShiftDto # noqa: PLC0415
        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_.isoformat()

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to.isoformat()

        items: list[dict[str, Any]] | None | Unset
        if isinstance(self.items, Unset):
            items = UNSET
        elif isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        shifts: list[dict[str, Any]] | None | Unset
        if isinstance(self.shifts, Unset):
            shifts = UNSET
        elif isinstance(self.shifts, list):
            shifts = []
            for shifts_type_0_item_data in self.shifts:
                shifts_type_0_item = shifts_type_0_item_data.to_dict()
                shifts.append(shifts_type_0_item)


        else:
            shifts = self.shifts


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if items is not UNSET:
            field_dict["items"] = items
        if shifts is not UNSET:
            field_dict["shifts"] = shifts

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.shift_range_employee_dto import ShiftRangeEmployeeDto # noqa: PLC0415
        from ..models.shift_range_shift_dto import ShiftRangeShiftDto # noqa: PLC0415
        d = dict(src_dict)
        _from_ = d.pop("from", UNSET)
        from_: datetime.date | Unset
        if isinstance(_from_,  Unset):
            from_ = UNSET
        else:
            from_ = datetime.date.fromisoformat(_from_)




        _to = d.pop("to", UNSET)
        to: datetime.date | Unset
        if isinstance(_to,  Unset):
            to = UNSET
        else:
            to = datetime.date.fromisoformat(_to)




        def _parse_items(data: object) -> list[ShiftRangeEmployeeDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = ShiftRangeEmployeeDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ShiftRangeEmployeeDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        def _parse_shifts(data: object) -> list[ShiftRangeShiftDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shifts_type_0 = []
                _shifts_type_0 = data
                for shifts_type_0_item_data in (_shifts_type_0):
                    shifts_type_0_item = ShiftRangeShiftDto.from_dict(shifts_type_0_item_data)



                    shifts_type_0.append(shifts_type_0_item)

                return shifts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ShiftRangeShiftDto] | None | Unset, data)

        shifts = _parse_shifts(d.pop("shifts", UNSET))


        shift_range_dto = cls(
            from_=from_,
            to=to,
            items=items,
            shifts=shifts,
        )

        return shift_range_dto

