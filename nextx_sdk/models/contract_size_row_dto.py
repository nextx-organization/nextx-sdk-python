from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="ContractSizeRowDto")



@_attrs_define
class ContractSizeRowDto:
    

    bucket: None | str
    """ Mức đạt: `GOOD` tốt, `AVERAGE` trung bình, `NONE` chưa có """
    min_value: float
    """ Giá trị từ, VND """
    contract_count: int
    """ Số hợp đồng """
    percent: float
    """ Tỷ lệ, % """
    total_value: float
    """ Tổng giá trị, VND """
    max_value: float | None | Unset = UNSET
    """ Giá trị đến, VND """





    def to_dict(self) -> dict[str, Any]:
        bucket: None | str
        bucket = self.bucket

        min_value = self.min_value

        contract_count = self.contract_count

        percent = self.percent

        total_value = self.total_value

        max_value: float | None | Unset
        if isinstance(self.max_value, Unset):
            max_value = UNSET
        else:
            max_value = self.max_value


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "bucket": bucket,
            "minValue": min_value,
            "contractCount": contract_count,
            "percent": percent,
            "totalValue": total_value,
        })
        if max_value is not UNSET:
            field_dict["maxValue"] = max_value

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_bucket(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        bucket = _parse_bucket(d.pop("bucket"))


        min_value = d.pop("minValue")

        contract_count = d.pop("contractCount")

        percent = d.pop("percent")

        total_value = d.pop("totalValue")

        def _parse_max_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_value = _parse_max_value(d.pop("maxValue", UNSET))


        contract_size_row_dto = cls(
            bucket=bucket,
            min_value=min_value,
            contract_count=contract_count,
            percent=percent,
            total_value=total_value,
            max_value=max_value,
        )

        return contract_size_row_dto

