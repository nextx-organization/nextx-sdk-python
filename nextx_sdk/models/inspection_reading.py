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






T = TypeVar("T", bound="InspectionReading")



@_attrs_define
class InspectionReading:
    

    criterion_id: UUID | Unset = UNSET
    """ Id tiêu chí """
    values: list[float] | None | Unset = UNSET
    """ Số đo từng mẫu """
    checked_samples: int | Unset = UNSET
    """ Số mẫu đã xem """
    failed_samples: int | Unset = UNSET
    """ Số mẫu lỗi """
    instrument_id: None | Unset | UUID = UNSET
    """ Id dụng cụ đo """
    instrument_name: None | str | Unset = UNSET
    """ Tên dụng cụ đo """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    recorded_by: UUID | Unset = UNSET
    """ Id người ghi """
    recorded_at: datetime.datetime | Unset = UNSET
    """ Thời điểm ghi """





    def to_dict(self) -> dict[str, Any]:
        criterion_id: str | Unset = UNSET
        if not isinstance(self.criterion_id, Unset):
            criterion_id = str(self.criterion_id)

        values: list[float] | None | Unset
        if isinstance(self.values, Unset):
            values = UNSET
        elif isinstance(self.values, list):
            values = self.values


        else:
            values = self.values

        checked_samples = self.checked_samples

        failed_samples = self.failed_samples

        instrument_id: None | str | Unset
        if isinstance(self.instrument_id, Unset):
            instrument_id = UNSET
        elif isinstance(self.instrument_id, UUID):
            instrument_id = str(self.instrument_id)
        else:
            instrument_id = self.instrument_id

        instrument_name: None | str | Unset
        if isinstance(self.instrument_name, Unset):
            instrument_name = UNSET
        else:
            instrument_name = self.instrument_name

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        recorded_by: str | Unset = UNSET
        if not isinstance(self.recorded_by, Unset):
            recorded_by = str(self.recorded_by)

        recorded_at: str | Unset = UNSET
        if not isinstance(self.recorded_at, Unset):
            recorded_at = self.recorded_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if criterion_id is not UNSET:
            field_dict["criterionId"] = criterion_id
        if values is not UNSET:
            field_dict["values"] = values
        if checked_samples is not UNSET:
            field_dict["checkedSamples"] = checked_samples
        if failed_samples is not UNSET:
            field_dict["failedSamples"] = failed_samples
        if instrument_id is not UNSET:
            field_dict["instrumentId"] = instrument_id
        if instrument_name is not UNSET:
            field_dict["instrumentName"] = instrument_name
        if note is not UNSET:
            field_dict["note"] = note
        if recorded_by is not UNSET:
            field_dict["recordedBy"] = recorded_by
        if recorded_at is not UNSET:
            field_dict["recordedAt"] = recorded_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _criterion_id = d.pop("criterionId", UNSET)
        criterion_id: UUID | Unset
        if isinstance(_criterion_id,  Unset):
            criterion_id = UNSET
        else:
            criterion_id = UUID(_criterion_id)




        def _parse_values(data: object) -> list[float] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                values_type_0 = cast(list[float], data)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[float] | None | Unset, data)

        values = _parse_values(d.pop("values", UNSET))


        checked_samples = d.pop("checkedSamples", UNSET)

        failed_samples = d.pop("failedSamples", UNSET)

        def _parse_instrument_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                instrument_id_type_0 = UUID(data)



                return instrument_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        instrument_id = _parse_instrument_id(d.pop("instrumentId", UNSET))


        def _parse_instrument_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        instrument_name = _parse_instrument_name(d.pop("instrumentName", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        _recorded_by = d.pop("recordedBy", UNSET)
        recorded_by: UUID | Unset
        if isinstance(_recorded_by,  Unset):
            recorded_by = UNSET
        else:
            recorded_by = UUID(_recorded_by)




        _recorded_at = d.pop("recordedAt", UNSET)
        recorded_at: datetime.datetime | Unset
        if isinstance(_recorded_at,  Unset):
            recorded_at = UNSET
        else:
            recorded_at = datetime.datetime.fromisoformat(_recorded_at)




        inspection_reading = cls(
            criterion_id=criterion_id,
            values=values,
            checked_samples=checked_samples,
            failed_samples=failed_samples,
            instrument_id=instrument_id,
            instrument_name=instrument_name,
            note=note,
            recorded_by=recorded_by,
            recorded_at=recorded_at,
        )

        return inspection_reading

