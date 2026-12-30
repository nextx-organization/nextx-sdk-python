from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.sampling_rule_mode import check_sampling_rule_mode
from ..models.sampling_rule_mode import SamplingRuleMode
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.sampling_band import SamplingBand





T = TypeVar("T", bound="SamplingRule")



@_attrs_define
class SamplingRule:
    

    mode: SamplingRuleMode | Unset = UNSET
    """ Số mẫu tính theo: `LOT_SIZE` cỡ lô, `PER_BATCH` mỗi mẻ, `PER_LOT` cả lô """
    samples: int | Unset = UNSET
    """ Số mẫu """
    bands: list[SamplingBand] | None | Unset = UNSET
    """ Số mẫu theo từng cỡ lô """





    def to_dict(self) -> dict[str, Any]:
        from ..models.sampling_band import SamplingBand # noqa: PLC0415
        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode


        samples = self.samples

        bands: list[dict[str, Any]] | None | Unset
        if isinstance(self.bands, Unset):
            bands = UNSET
        elif isinstance(self.bands, list):
            bands = []
            for bands_type_0_item_data in self.bands:
                bands_type_0_item = bands_type_0_item_data.to_dict()
                bands.append(bands_type_0_item)


        else:
            bands = self.bands


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if mode is not UNSET:
            field_dict["mode"] = mode
        if samples is not UNSET:
            field_dict["samples"] = samples
        if bands is not UNSET:
            field_dict["bands"] = bands

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sampling_band import SamplingBand # noqa: PLC0415
        d = dict(src_dict)
        _mode = d.pop("mode", UNSET)
        mode: SamplingRuleMode | Unset
        if isinstance(_mode,  Unset):
            mode = UNSET
        else:
            mode = check_sampling_rule_mode(_mode)




        samples = d.pop("samples", UNSET)

        def _parse_bands(data: object) -> list[SamplingBand] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                bands_type_0 = []
                _bands_type_0 = data
                for bands_type_0_item_data in (_bands_type_0):
                    bands_type_0_item = SamplingBand.from_dict(bands_type_0_item_data)



                    bands_type_0.append(bands_type_0_item)

                return bands_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SamplingBand] | None | Unset, data)

        bands = _parse_bands(d.pop("bands", UNSET))


        sampling_rule = cls(
            mode=mode,
            samples=samples,
            bands=bands,
        )

        return sampling_rule

