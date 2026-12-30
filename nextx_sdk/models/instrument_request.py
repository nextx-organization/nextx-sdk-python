from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="InstrumentRequest")



@_attrs_define
class InstrumentRequest:
    

    code: None | str
    """ Mã """
    name: None | str
    """ Tên """
    calibrated_on: datetime.date | None | Unset = UNSET
    """ Ngày hiệu chuẩn """
    calibration_due_on: datetime.date | None | Unset = UNSET
    """ Hạn hiệu chuẩn tới """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    is_active: bool | Unset = UNSET
    """ Đang dùng """





    def to_dict(self) -> dict[str, Any]:
        code: None | str
        code = self.code

        name: None | str
        name = self.name

        calibrated_on: None | str | Unset
        if isinstance(self.calibrated_on, Unset):
            calibrated_on = UNSET
        elif isinstance(self.calibrated_on, datetime.date):
            calibrated_on = self.calibrated_on.isoformat()
        else:
            calibrated_on = self.calibrated_on

        calibration_due_on: None | str | Unset
        if isinstance(self.calibration_due_on, Unset):
            calibration_due_on = UNSET
        elif isinstance(self.calibration_due_on, datetime.date):
            calibration_due_on = self.calibration_due_on.isoformat()
        else:
            calibration_due_on = self.calibration_due_on

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        is_active = self.is_active


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "code": code,
            "name": name,
        })
        if calibrated_on is not UNSET:
            field_dict["calibratedOn"] = calibrated_on
        if calibration_due_on is not UNSET:
            field_dict["calibrationDueOn"] = calibration_due_on
        if note is not UNSET:
            field_dict["note"] = note
        if is_active is not UNSET:
            field_dict["isActive"] = is_active

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        code = _parse_code(d.pop("code"))


        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_calibrated_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                calibrated_on_type_0 = datetime.date.fromisoformat(data)



                return calibrated_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        calibrated_on = _parse_calibrated_on(d.pop("calibratedOn", UNSET))


        def _parse_calibration_due_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                calibration_due_on_type_0 = datetime.date.fromisoformat(data)



                return calibration_due_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        calibration_due_on = _parse_calibration_due_on(d.pop("calibrationDueOn", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        is_active = d.pop("isActive", UNSET)

        instrument_request = cls(
            code=code,
            name=name,
            calibrated_on=calibrated_on,
            calibration_due_on=calibration_due_on,
            note=note,
            is_active=is_active,
        )

        return instrument_request

