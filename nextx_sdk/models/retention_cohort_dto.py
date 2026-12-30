from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="RetentionCohortDto")



@_attrs_define
class RetentionCohortDto:
    

    month: datetime.date | Unset = UNSET
    """ Tháng, 1 đến 12 """
    size: int | Unset = UNSET
    """ Số bản ghi mỗi trang """
    retained: list[float] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        month: str | Unset = UNSET
        if not isinstance(self.month, Unset):
            month = self.month.isoformat()

        size = self.size

        retained: list[float] | None | Unset
        if isinstance(self.retained, Unset):
            retained = UNSET
        elif isinstance(self.retained, list):
            retained = self.retained


        else:
            retained = self.retained


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if month is not UNSET:
            field_dict["month"] = month
        if size is not UNSET:
            field_dict["size"] = size
        if retained is not UNSET:
            field_dict["retained"] = retained

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _month = d.pop("month", UNSET)
        month: datetime.date | Unset
        if isinstance(_month,  Unset):
            month = UNSET
        else:
            month = datetime.date.fromisoformat(_month)




        size = d.pop("size", UNSET)

        def _parse_retained(data: object) -> list[float] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                retained_type_0 = cast(list[float], data)

                return retained_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[float] | None | Unset, data)

        retained = _parse_retained(d.pop("retained", UNSET))


        retention_cohort_dto = cls(
            month=month,
            size=size,
            retained=retained,
        )

        return retention_cohort_dto

