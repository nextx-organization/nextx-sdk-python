from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.inspection_criterion import InspectionCriterion
  from ..models.inspection_reading import InspectionReading





T = TypeVar("T", bound="InspectionLineDto")



@_attrs_define
class InspectionLineDto:
    

    criterion: InspectionCriterion | Unset = UNSET
    reading: InspectionReading | Unset = UNSET
    passed: bool | None | Unset = UNSET
    """ `true` khi đạt """





    def to_dict(self) -> dict[str, Any]:
        from ..models.inspection_criterion import InspectionCriterion # noqa: PLC0415
        from ..models.inspection_reading import InspectionReading # noqa: PLC0415
        criterion: dict[str, Any] | Unset = UNSET
        if not isinstance(self.criterion, Unset):
            criterion = self.criterion.to_dict()

        reading: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reading, Unset):
            reading = self.reading.to_dict()

        passed: bool | None | Unset
        if isinstance(self.passed, Unset):
            passed = UNSET
        else:
            passed = self.passed


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if criterion is not UNSET:
            field_dict["criterion"] = criterion
        if reading is not UNSET:
            field_dict["reading"] = reading
        if passed is not UNSET:
            field_dict["passed"] = passed

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.inspection_criterion import InspectionCriterion # noqa: PLC0415
        from ..models.inspection_reading import InspectionReading # noqa: PLC0415
        d = dict(src_dict)
        _criterion = d.pop("criterion", UNSET)
        criterion: InspectionCriterion | Unset
        if isinstance(_criterion,  Unset):
            criterion = UNSET
        else:
            criterion = InspectionCriterion.from_dict(_criterion)




        _reading = d.pop("reading", UNSET)
        reading: InspectionReading | Unset
        if isinstance(_reading,  Unset):
            reading = UNSET
        else:
            reading = InspectionReading.from_dict(_reading)




        def _parse_passed(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        passed = _parse_passed(d.pop("passed", UNSET))


        inspection_line_dto = cls(
            criterion=criterion,
            reading=reading,
            passed=passed,
        )

        return inspection_line_dto

