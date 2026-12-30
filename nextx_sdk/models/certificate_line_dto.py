from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CertificateLineDto")



@_attrs_define
class CertificateLineDto:
    

    name: None | str | Unset = UNSET
    """ Tên """
    standard: None | str | Unset = UNSET
    """ Tiêu chuẩn áp dụng """
    result: None | str | Unset = UNSET
    """ Kết quả """
    samples: int | Unset = UNSET
    """ Số mẫu """
    passed: bool | Unset = UNSET
    """ `true` khi đạt """
    inspection_code: None | str | Unset = UNSET
    """ Mã phiếu kiểm """





    def to_dict(self) -> dict[str, Any]:
        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        standard: None | str | Unset
        if isinstance(self.standard, Unset):
            standard = UNSET
        else:
            standard = self.standard

        result: None | str | Unset
        if isinstance(self.result, Unset):
            result = UNSET
        else:
            result = self.result

        samples = self.samples

        passed = self.passed

        inspection_code: None | str | Unset
        if isinstance(self.inspection_code, Unset):
            inspection_code = UNSET
        else:
            inspection_code = self.inspection_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if name is not UNSET:
            field_dict["name"] = name
        if standard is not UNSET:
            field_dict["standard"] = standard
        if result is not UNSET:
            field_dict["result"] = result
        if samples is not UNSET:
            field_dict["samples"] = samples
        if passed is not UNSET:
            field_dict["passed"] = passed
        if inspection_code is not UNSET:
            field_dict["inspectionCode"] = inspection_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_standard(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        standard = _parse_standard(d.pop("standard", UNSET))


        def _parse_result(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        result = _parse_result(d.pop("result", UNSET))


        samples = d.pop("samples", UNSET)

        passed = d.pop("passed", UNSET)

        def _parse_inspection_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        inspection_code = _parse_inspection_code(d.pop("inspectionCode", UNSET))


        certificate_line_dto = cls(
            name=name,
            standard=standard,
            result=result,
            samples=samples,
            passed=passed,
            inspection_code=inspection_code,
        )

        return certificate_line_dto

