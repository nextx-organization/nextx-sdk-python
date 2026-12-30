from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="EmployeeMonthAnomalyDto")



@_attrs_define
class EmployeeMonthAnomalyDto:
    

    date: datetime.date | Unset = UNSET
    """ Ngày """
    anomaly_type: None | str | Unset = UNSET
    """ Loại bất thường """
    detected_at: datetime.datetime | Unset = UNSET
    """ Phát hiện lúc """





    def to_dict(self) -> dict[str, Any]:
        date: str | Unset = UNSET
        if not isinstance(self.date, Unset):
            date = self.date.isoformat()

        anomaly_type: None | str | Unset
        if isinstance(self.anomaly_type, Unset):
            anomaly_type = UNSET
        else:
            anomaly_type = self.anomaly_type

        detected_at: str | Unset = UNSET
        if not isinstance(self.detected_at, Unset):
            detected_at = self.detected_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if date is not UNSET:
            field_dict["date"] = date
        if anomaly_type is not UNSET:
            field_dict["anomalyType"] = anomaly_type
        if detected_at is not UNSET:
            field_dict["detectedAt"] = detected_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _date = d.pop("date", UNSET)
        date: datetime.date | Unset
        if isinstance(_date,  Unset):
            date = UNSET
        else:
            date = datetime.date.fromisoformat(_date)




        def _parse_anomaly_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        anomaly_type = _parse_anomaly_type(d.pop("anomalyType", UNSET))


        _detected_at = d.pop("detectedAt", UNSET)
        detected_at: datetime.datetime | Unset
        if isinstance(_detected_at,  Unset):
            detected_at = UNSET
        else:
            detected_at = datetime.datetime.fromisoformat(_detected_at)




        employee_month_anomaly_dto = cls(
            date=date,
            anomaly_type=anomaly_type,
            detected_at=detected_at,
        )

        return employee_month_anomaly_dto

