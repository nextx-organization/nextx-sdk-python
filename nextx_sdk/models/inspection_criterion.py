from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.inspection_criterion_severity import check_inspection_criterion_severity
from ..models.inspection_criterion_severity import InspectionCriterionSeverity
from ..models.inspection_criterion_type import check_inspection_criterion_type
from ..models.inspection_criterion_type import InspectionCriterionType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.sampling_rule import SamplingRule





T = TypeVar("T", bound="InspectionCriterion")



@_attrs_define
class InspectionCriterion:
    

    name: None | str
    """ Tên """
    sampling: SamplingRule
    id: UUID | Unset = UNSET
    """ Id bản ghi """
    type_: InspectionCriterionType | Unset = UNSET
    """ Loại """
    severity: InspectionCriterionSeverity | Unset = UNSET
    """ Mức độ: `MAJOR` nặng, `CRITICAL` nghiêm trọng """
    target: float | None | Unset = UNSET
    """ Mục tiêu """
    min_: float | None | Unset = UNSET
    """ Nhỏ nhất """
    max_: float | None | Unset = UNSET
    """ Lớn nhất """
    unit: None | str | Unset = UNSET
    """ Đơn vị tính """
    standard: None | str | Unset = UNSET
    """ Tiêu chuẩn áp dụng """
    result_after_hours: int | None | Unset = UNSET
    """ Số giờ chờ kết quả phòng thí nghiệm """
    instrument_id: None | Unset | UUID = UNSET
    """ Id dụng cụ đo """
    instrument_name: None | str | Unset = UNSET
    """ Tên dụng cụ đo """
    save_to_lot: bool | Unset = UNSET
    """ Ghi giá trị đo vào thông tin lô hàng """
    required_samples: int | Unset = UNSET
    """ Số mẫu phải có, hệ thống tự tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.sampling_rule import SamplingRule # noqa: PLC0415
        name: None | str
        name = self.name

        sampling = self.sampling.to_dict()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        severity: str | Unset = UNSET
        if not isinstance(self.severity, Unset):
            severity = self.severity


        target: float | None | Unset
        if isinstance(self.target, Unset):
            target = UNSET
        else:
            target = self.target

        min_: float | None | Unset
        if isinstance(self.min_, Unset):
            min_ = UNSET
        else:
            min_ = self.min_

        max_: float | None | Unset
        if isinstance(self.max_, Unset):
            max_ = UNSET
        else:
            max_ = self.max_

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        standard: None | str | Unset
        if isinstance(self.standard, Unset):
            standard = UNSET
        else:
            standard = self.standard

        result_after_hours: int | None | Unset
        if isinstance(self.result_after_hours, Unset):
            result_after_hours = UNSET
        else:
            result_after_hours = self.result_after_hours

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

        save_to_lot = self.save_to_lot

        required_samples = self.required_samples


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "sampling": sampling,
        })
        if id is not UNSET:
            field_dict["id"] = id
        if type_ is not UNSET:
            field_dict["type"] = type_
        if severity is not UNSET:
            field_dict["severity"] = severity
        if target is not UNSET:
            field_dict["target"] = target
        if min_ is not UNSET:
            field_dict["min"] = min_
        if max_ is not UNSET:
            field_dict["max"] = max_
        if unit is not UNSET:
            field_dict["unit"] = unit
        if standard is not UNSET:
            field_dict["standard"] = standard
        if result_after_hours is not UNSET:
            field_dict["resultAfterHours"] = result_after_hours
        if instrument_id is not UNSET:
            field_dict["instrumentId"] = instrument_id
        if instrument_name is not UNSET:
            field_dict["instrumentName"] = instrument_name
        if save_to_lot is not UNSET:
            field_dict["saveToLot"] = save_to_lot
        if required_samples is not UNSET:
            field_dict["requiredSamples"] = required_samples

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sampling_rule import SamplingRule # noqa: PLC0415
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        sampling = SamplingRule.from_dict(d.pop("sampling"))




        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _type_ = d.pop("type", UNSET)
        type_: InspectionCriterionType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_inspection_criterion_type(_type_)




        _severity = d.pop("severity", UNSET)
        severity: InspectionCriterionSeverity | Unset
        if isinstance(_severity,  Unset):
            severity = UNSET
        else:
            severity = check_inspection_criterion_severity(_severity)




        def _parse_target(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        target = _parse_target(d.pop("target", UNSET))


        def _parse_min_(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_ = _parse_min_(d.pop("min", UNSET))


        def _parse_max_(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_ = _parse_max_(d.pop("max", UNSET))


        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        def _parse_standard(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        standard = _parse_standard(d.pop("standard", UNSET))


        def _parse_result_after_hours(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        result_after_hours = _parse_result_after_hours(d.pop("resultAfterHours", UNSET))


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


        save_to_lot = d.pop("saveToLot", UNSET)

        required_samples = d.pop("requiredSamples", UNSET)

        inspection_criterion = cls(
            name=name,
            sampling=sampling,
            id=id,
            type_=type_,
            severity=severity,
            target=target,
            min_=min_,
            max_=max_,
            unit=unit,
            standard=standard,
            result_after_hours=result_after_hours,
            instrument_id=instrument_id,
            instrument_name=instrument_name,
            save_to_lot=save_to_lot,
            required_samples=required_samples,
        )

        return inspection_criterion

