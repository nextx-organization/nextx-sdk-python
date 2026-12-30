from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.recipe_parameter import RecipeParameter





T = TypeVar("T", bound="RecipeStep")



@_attrs_define
class RecipeStep:
    

    text: None | str | Unset = UNSET
    """ Nội dung """
    component_ids: list[UUID] | None | Unset = UNSET
    """ Id các thành phần """
    parameters: list[RecipeParameter] | None | Unset = UNSET
    """ Các thông số """
    repeat_minutes: int | None | Unset = UNSET
    """ Lặp lại sau số phút """
    leader_signs: bool | Unset = UNSET
    """ Tổ trưởng phải ký """





    def to_dict(self) -> dict[str, Any]:
        from ..models.recipe_parameter import RecipeParameter # noqa: PLC0415
        text: None | str | Unset
        if isinstance(self.text, Unset):
            text = UNSET
        else:
            text = self.text

        component_ids: list[str] | None | Unset
        if isinstance(self.component_ids, Unset):
            component_ids = UNSET
        elif isinstance(self.component_ids, list):
            component_ids = []
            for component_ids_type_0_item_data in self.component_ids:
                component_ids_type_0_item = str(component_ids_type_0_item_data)
                component_ids.append(component_ids_type_0_item)


        else:
            component_ids = self.component_ids

        parameters: list[dict[str, Any]] | None | Unset
        if isinstance(self.parameters, Unset):
            parameters = UNSET
        elif isinstance(self.parameters, list):
            parameters = []
            for parameters_type_0_item_data in self.parameters:
                parameters_type_0_item = parameters_type_0_item_data.to_dict()
                parameters.append(parameters_type_0_item)


        else:
            parameters = self.parameters

        repeat_minutes: int | None | Unset
        if isinstance(self.repeat_minutes, Unset):
            repeat_minutes = UNSET
        else:
            repeat_minutes = self.repeat_minutes

        leader_signs = self.leader_signs


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if text is not UNSET:
            field_dict["text"] = text
        if component_ids is not UNSET:
            field_dict["componentIds"] = component_ids
        if parameters is not UNSET:
            field_dict["parameters"] = parameters
        if repeat_minutes is not UNSET:
            field_dict["repeatMinutes"] = repeat_minutes
        if leader_signs is not UNSET:
            field_dict["leaderSigns"] = leader_signs

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recipe_parameter import RecipeParameter # noqa: PLC0415
        d = dict(src_dict)
        def _parse_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text = _parse_text(d.pop("text", UNSET))


        def _parse_component_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                component_ids_type_0 = []
                _component_ids_type_0 = data
                for component_ids_type_0_item_data in (_component_ids_type_0):
                    component_ids_type_0_item = UUID(component_ids_type_0_item_data)



                    component_ids_type_0.append(component_ids_type_0_item)

                return component_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        component_ids = _parse_component_ids(d.pop("componentIds", UNSET))


        def _parse_parameters(data: object) -> list[RecipeParameter] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                parameters_type_0 = []
                _parameters_type_0 = data
                for parameters_type_0_item_data in (_parameters_type_0):
                    parameters_type_0_item = RecipeParameter.from_dict(parameters_type_0_item_data)



                    parameters_type_0.append(parameters_type_0_item)

                return parameters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecipeParameter] | None | Unset, data)

        parameters = _parse_parameters(d.pop("parameters", UNSET))


        def _parse_repeat_minutes(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        repeat_minutes = _parse_repeat_minutes(d.pop("repeatMinutes", UNSET))


        leader_signs = d.pop("leaderSigns", UNSET)

        recipe_step = cls(
            text=text,
            component_ids=component_ids,
            parameters=parameters,
            repeat_minutes=repeat_minutes,
            leader_signs=leader_signs,
        )

        return recipe_step

