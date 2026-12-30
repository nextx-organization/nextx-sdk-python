from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.recipe_step import RecipeStep





T = TypeVar("T", bound="RecipePhase")



@_attrs_define
class RecipePhase:
    

    no: int | Unset = UNSET
    """ Số thứ tự """
    name: None | str | Unset = UNSET
    """ Tên """
    operation_no: int | None | Unset = UNSET
    """ Số công đoạn """
    condition: None | str | Unset = UNSET
    """ Điều kiện """
    steps: list[RecipeStep] | None | Unset = UNSET
    """ Các bước """





    def to_dict(self) -> dict[str, Any]:
        from ..models.recipe_step import RecipeStep # noqa: PLC0415
        no = self.no

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        operation_no: int | None | Unset
        if isinstance(self.operation_no, Unset):
            operation_no = UNSET
        else:
            operation_no = self.operation_no

        condition: None | str | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        else:
            condition = self.condition

        steps: list[dict[str, Any]] | None | Unset
        if isinstance(self.steps, Unset):
            steps = UNSET
        elif isinstance(self.steps, list):
            steps = []
            for steps_type_0_item_data in self.steps:
                steps_type_0_item = steps_type_0_item_data.to_dict()
                steps.append(steps_type_0_item)


        else:
            steps = self.steps


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if no is not UNSET:
            field_dict["no"] = no
        if name is not UNSET:
            field_dict["name"] = name
        if operation_no is not UNSET:
            field_dict["operationNo"] = operation_no
        if condition is not UNSET:
            field_dict["condition"] = condition
        if steps is not UNSET:
            field_dict["steps"] = steps

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recipe_step import RecipeStep # noqa: PLC0415
        d = dict(src_dict)
        no = d.pop("no", UNSET)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_operation_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        operation_no = _parse_operation_no(d.pop("operationNo", UNSET))


        def _parse_condition(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        condition = _parse_condition(d.pop("condition", UNSET))


        def _parse_steps(data: object) -> list[RecipeStep] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                steps_type_0 = []
                _steps_type_0 = data
                for steps_type_0_item_data in (_steps_type_0):
                    steps_type_0_item = RecipeStep.from_dict(steps_type_0_item_data)



                    steps_type_0.append(steps_type_0_item)

                return steps_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecipeStep] | None | Unset, data)

        steps = _parse_steps(d.pop("steps", UNSET))


        recipe_phase = cls(
            no=no,
            name=name,
            operation_no=operation_no,
            condition=condition,
            steps=steps,
        )

        return recipe_phase

