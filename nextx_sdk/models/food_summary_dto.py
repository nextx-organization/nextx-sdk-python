from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="FoodSummaryDto")



@_attrs_define
class FoodSummaryDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    is_system: bool
    """ Có sẵn của hệ thống """
    is_library: bool
    alias: None | str | Unset = UNSET
    """ Tên gợi nhớ """
    category: None | str | Unset = UNSET
    """ Nhóm phân loại """
    calories_per_100_g: float | None | Unset = UNSET
    unit: None | str | Unset = UNSET
    """ Đơn vị tính """
    serving_unit: None | str | Unset = UNSET
    serving_grams: float | None | Unset = UNSET
    serving_step: float | None | Unset = UNSET
    image_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name: None | str
        name = self.name

        is_system = self.is_system

        is_library = self.is_library

        alias: None | str | Unset
        if isinstance(self.alias, Unset):
            alias = UNSET
        else:
            alias = self.alias

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category

        calories_per_100_g: float | None | Unset
        if isinstance(self.calories_per_100_g, Unset):
            calories_per_100_g = UNSET
        else:
            calories_per_100_g = self.calories_per_100_g

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit

        serving_unit: None | str | Unset
        if isinstance(self.serving_unit, Unset):
            serving_unit = UNSET
        else:
            serving_unit = self.serving_unit

        serving_grams: float | None | Unset
        if isinstance(self.serving_grams, Unset):
            serving_grams = UNSET
        else:
            serving_grams = self.serving_grams

        serving_step: float | None | Unset
        if isinstance(self.serving_step, Unset):
            serving_step = UNSET
        else:
            serving_step = self.serving_step

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "isSystem": is_system,
            "isLibrary": is_library,
        })
        if alias is not UNSET:
            field_dict["alias"] = alias
        if category is not UNSET:
            field_dict["category"] = category
        if calories_per_100_g is not UNSET:
            field_dict["caloriesPer100g"] = calories_per_100_g
        if unit is not UNSET:
            field_dict["unit"] = unit
        if serving_unit is not UNSET:
            field_dict["servingUnit"] = serving_unit
        if serving_grams is not UNSET:
            field_dict["servingGrams"] = serving_grams
        if serving_step is not UNSET:
            field_dict["servingStep"] = serving_step
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        is_system = d.pop("isSystem")

        is_library = d.pop("isLibrary")

        def _parse_alias(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alias = _parse_alias(d.pop("alias", UNSET))


        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        def _parse_calories_per_100_g(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        calories_per_100_g = _parse_calories_per_100_g(d.pop("caloriesPer100g", UNSET))


        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        def _parse_serving_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        serving_unit = _parse_serving_unit(d.pop("servingUnit", UNSET))


        def _parse_serving_grams(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        serving_grams = _parse_serving_grams(d.pop("servingGrams", UNSET))


        def _parse_serving_step(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        serving_step = _parse_serving_step(d.pop("servingStep", UNSET))


        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))


        food_summary_dto = cls(
            id=id,
            name=name,
            is_system=is_system,
            is_library=is_library,
            alias=alias,
            category=category,
            calories_per_100_g=calories_per_100_g,
            unit=unit,
            serving_unit=serving_unit,
            serving_grams=serving_grams,
            serving_step=serving_step,
            image_url=image_url,
        )

        return food_summary_dto

