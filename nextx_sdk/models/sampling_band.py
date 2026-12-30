from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SamplingBand")



@_attrs_define
class SamplingBand:
    

    up_to: float | None | Unset = UNSET
    """ Cỡ lô đến mức này, bỏ trống là lớn hơn mọi mức trên """
    samples: int | Unset = UNSET
    """ Số mẫu """





    def to_dict(self) -> dict[str, Any]:
        up_to: float | None | Unset
        if isinstance(self.up_to, Unset):
            up_to = UNSET
        else:
            up_to = self.up_to

        samples = self.samples


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if up_to is not UNSET:
            field_dict["upTo"] = up_to
        if samples is not UNSET:
            field_dict["samples"] = samples

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_up_to(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        up_to = _parse_up_to(d.pop("upTo", UNSET))


        samples = d.pop("samples", UNSET)

        sampling_band = cls(
            up_to=up_to,
            samples=samples,
        )

        return sampling_band

