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






T = TypeVar("T", bound="KeyResultDto")



@_attrs_define
class KeyResultDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    objective_id: UUID | Unset = UNSET
    """ Id mục tiêu """
    name: None | str | Unset = UNSET
    """ Tên """
    start_value: float | Unset = UNSET
    """ Giá trị ban đầu """
    current_value: float | Unset = UNSET
    """ Giá trị hiện tại """
    target_value: float | Unset = UNSET
    """ Giá trị cần đạt """
    unit: None | str | Unset = UNSET
    """ Đơn vị đo """
    sort_order: int | Unset = UNSET
    """ Thứ tự hiển thị """
    progress_percent: int | Unset = UNSET
    """ Tiến độ, % """
    last_check_in_at: datetime.datetime | None | Unset = UNSET
    """ Lần cập nhật gần nhất """
    is_stale: bool | Unset = UNSET
    """ `true` khi lâu chưa cập nhật """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        objective_id: str | Unset = UNSET
        if not isinstance(self.objective_id, Unset):
            objective_id = str(self.objective_id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        start_value = self.start_value

        current_value = self.current_value

        target_value = self.target_value

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        sort_order = self.sort_order

        progress_percent = self.progress_percent

        last_check_in_at: None | str | Unset
        if isinstance(self.last_check_in_at, Unset):
            last_check_in_at = UNSET
        elif isinstance(self.last_check_in_at, datetime.datetime):
            last_check_in_at = self.last_check_in_at.isoformat()
        else:
            last_check_in_at = self.last_check_in_at

        is_stale = self.is_stale


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if objective_id is not UNSET:
            field_dict["objectiveId"] = objective_id
        if name is not UNSET:
            field_dict["name"] = name
        if start_value is not UNSET:
            field_dict["startValue"] = start_value
        if current_value is not UNSET:
            field_dict["currentValue"] = current_value
        if target_value is not UNSET:
            field_dict["targetValue"] = target_value
        if unit is not UNSET:
            field_dict["unit"] = unit
        if sort_order is not UNSET:
            field_dict["sortOrder"] = sort_order
        if progress_percent is not UNSET:
            field_dict["progressPercent"] = progress_percent
        if last_check_in_at is not UNSET:
            field_dict["lastCheckInAt"] = last_check_in_at
        if is_stale is not UNSET:
            field_dict["isStale"] = is_stale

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




        _objective_id = d.pop("objectiveId", UNSET)
        objective_id: UUID | Unset
        if isinstance(_objective_id,  Unset):
            objective_id = UNSET
        else:
            objective_id = UUID(_objective_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        start_value = d.pop("startValue", UNSET)

        current_value = d.pop("currentValue", UNSET)

        target_value = d.pop("targetValue", UNSET)

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        sort_order = d.pop("sortOrder", UNSET)

        progress_percent = d.pop("progressPercent", UNSET)

        def _parse_last_check_in_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_check_in_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_check_in_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_check_in_at = _parse_last_check_in_at(d.pop("lastCheckInAt", UNSET))


        is_stale = d.pop("isStale", UNSET)

        key_result_dto = cls(
            id=id,
            objective_id=objective_id,
            name=name,
            start_value=start_value,
            current_value=current_value,
            target_value=target_value,
            unit=unit,
            sort_order=sort_order,
            progress_percent=progress_percent,
            last_check_in_at=last_check_in_at,
            is_stale=is_stale,
        )

        return key_result_dto

