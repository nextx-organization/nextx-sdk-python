from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.recipe_phase import RecipePhase





T = TypeVar("T", bound="RecipeInput")



@_attrs_define
class RecipeInput:
    

    phases: list[RecipePhase] | None | Unset = UNSET
    """ Các giai đoạn """
    min_batch_qty: float | None | Unset = UNSET
    """ Lượng mẻ tối thiểu """
    max_batch_qty: float | None | Unset = UNSET
    """ Lượng mẻ tối đa """





    def to_dict(self) -> dict[str, Any]:
        from ..models.recipe_phase import RecipePhase # noqa: PLC0415
        phases: list[dict[str, Any]] | None | Unset
        if isinstance(self.phases, Unset):
            phases = UNSET
        elif isinstance(self.phases, list):
            phases = []
            for phases_type_0_item_data in self.phases:
                phases_type_0_item = phases_type_0_item_data.to_dict()
                phases.append(phases_type_0_item)


        else:
            phases = self.phases

        min_batch_qty: float | None | Unset
        if isinstance(self.min_batch_qty, Unset):
            min_batch_qty = UNSET
        else:
            min_batch_qty = self.min_batch_qty

        max_batch_qty: float | None | Unset
        if isinstance(self.max_batch_qty, Unset):
            max_batch_qty = UNSET
        else:
            max_batch_qty = self.max_batch_qty


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if phases is not UNSET:
            field_dict["phases"] = phases
        if min_batch_qty is not UNSET:
            field_dict["minBatchQty"] = min_batch_qty
        if max_batch_qty is not UNSET:
            field_dict["maxBatchQty"] = max_batch_qty

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recipe_phase import RecipePhase # noqa: PLC0415
        d = dict(src_dict)
        def _parse_phases(data: object) -> list[RecipePhase] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                phases_type_0 = []
                _phases_type_0 = data
                for phases_type_0_item_data in (_phases_type_0):
                    phases_type_0_item = RecipePhase.from_dict(phases_type_0_item_data)



                    phases_type_0.append(phases_type_0_item)

                return phases_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecipePhase] | None | Unset, data)

        phases = _parse_phases(d.pop("phases", UNSET))


        def _parse_min_batch_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_batch_qty = _parse_min_batch_qty(d.pop("minBatchQty", UNSET))


        def _parse_max_batch_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_batch_qty = _parse_max_batch_qty(d.pop("maxBatchQty", UNSET))


        recipe_input = cls(
            phases=phases,
            min_batch_qty=min_batch_qty,
            max_batch_qty=max_batch_qty,
        )

        return recipe_input

