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
  from ..models.leave_carry_over_dto import LeaveCarryOverDto





T = TypeVar("T", bound="LeaveCarryBatchDto")



@_attrs_define
class LeaveCarryBatchDto:
    

    from_year: int | Unset = UNSET
    """ Chuyển từ năm """
    to_year: int | Unset = UNSET
    """ Chuyển sang năm """
    employees_affected: int | Unset = UNSET
    """ Số nhân viên được chuyển phép """
    total_days_carried: float | Unset = UNSET
    """ Tổng số ngày phép đã chuyển """
    processed_at: datetime.datetime | Unset = UNSET
    """ Xử lý lúc """
    items: list[LeaveCarryOverDto] | None | Unset = UNSET
    """ Danh sách các dòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.leave_carry_over_dto import LeaveCarryOverDto # noqa: PLC0415
        from_year = self.from_year

        to_year = self.to_year

        employees_affected = self.employees_affected

        total_days_carried = self.total_days_carried

        processed_at: str | Unset = UNSET
        if not isinstance(self.processed_at, Unset):
            processed_at = self.processed_at.isoformat()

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


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if from_year is not UNSET:
            field_dict["fromYear"] = from_year
        if to_year is not UNSET:
            field_dict["toYear"] = to_year
        if employees_affected is not UNSET:
            field_dict["employeesAffected"] = employees_affected
        if total_days_carried is not UNSET:
            field_dict["totalDaysCarried"] = total_days_carried
        if processed_at is not UNSET:
            field_dict["processedAt"] = processed_at
        if items is not UNSET:
            field_dict["items"] = items

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.leave_carry_over_dto import LeaveCarryOverDto # noqa: PLC0415
        d = dict(src_dict)
        from_year = d.pop("fromYear", UNSET)

        to_year = d.pop("toYear", UNSET)

        employees_affected = d.pop("employeesAffected", UNSET)

        total_days_carried = d.pop("totalDaysCarried", UNSET)

        _processed_at = d.pop("processedAt", UNSET)
        processed_at: datetime.datetime | Unset
        if isinstance(_processed_at,  Unset):
            processed_at = UNSET
        else:
            processed_at = datetime.datetime.fromisoformat(_processed_at)




        def _parse_items(data: object) -> list[LeaveCarryOverDto] | None | Unset:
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
                    items_type_0_item = LeaveCarryOverDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeaveCarryOverDto] | None | Unset, data)

        items = _parse_items(d.pop("items", UNSET))


        leave_carry_batch_dto = cls(
            from_year=from_year,
            to_year=to_year,
            employees_affected=employees_affected,
            total_days_carried=total_days_carried,
            processed_at=processed_at,
            items=items,
        )

        return leave_carry_batch_dto

