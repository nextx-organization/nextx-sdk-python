from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="IntegrationFreezeDto")



@_attrs_define
class IntegrationFreezeDto:
    

    freeze_start: datetime.date
    """ Bảo lưu từ ngày """
    freeze_end: datetime.date
    """ Bảo lưu đến ngày """
    freeze_days: int
    """ Số ngày bảo lưu """
    is_scheduled: bool
    """ Đã lên lịch """
    actual_unfreeze_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc bảo lưu thật """





    def to_dict(self) -> dict[str, Any]:
        freeze_start = self.freeze_start.isoformat()

        freeze_end = self.freeze_end.isoformat()

        freeze_days = self.freeze_days

        is_scheduled = self.is_scheduled

        actual_unfreeze_date: None | str | Unset
        if isinstance(self.actual_unfreeze_date, Unset):
            actual_unfreeze_date = UNSET
        elif isinstance(self.actual_unfreeze_date, datetime.date):
            actual_unfreeze_date = self.actual_unfreeze_date.isoformat()
        else:
            actual_unfreeze_date = self.actual_unfreeze_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "freezeStart": freeze_start,
            "freezeEnd": freeze_end,
            "freezeDays": freeze_days,
            "isScheduled": is_scheduled,
        })
        if actual_unfreeze_date is not UNSET:
            field_dict["actualUnfreezeDate"] = actual_unfreeze_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        freeze_start = datetime.date.fromisoformat(d.pop("freezeStart"))




        freeze_end = datetime.date.fromisoformat(d.pop("freezeEnd"))




        freeze_days = d.pop("freezeDays")

        is_scheduled = d.pop("isScheduled")

        def _parse_actual_unfreeze_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                actual_unfreeze_date_type_0 = datetime.date.fromisoformat(data)



                return actual_unfreeze_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        actual_unfreeze_date = _parse_actual_unfreeze_date(d.pop("actualUnfreezeDate", UNSET))


        integration_freeze_dto = cls(
            freeze_start=freeze_start,
            freeze_end=freeze_end,
            freeze_days=freeze_days,
            is_scheduled=is_scheduled,
            actual_unfreeze_date=actual_unfreeze_date,
        )

        return integration_freeze_dto

