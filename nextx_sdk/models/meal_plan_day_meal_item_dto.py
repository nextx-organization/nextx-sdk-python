from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="MealPlanDayMealItemDto")



@_attrs_define
class MealPlanDayMealItemDto:
    

    id: UUID
    """ Id bản ghi """
    food_id: UUID
    """ Id món ăn """
    food_name: None | str
    """ Tên món ăn """
    quantity_g: float
    """ Khối lượng, gram """
    sort_order: int
    """ Thứ tự hiển thị """
    calories_per_100_g: float | None | Unset = UNSET
    """ Số kcal trong 100 gram """
    serving_unit: None | str | Unset = UNSET
    """ Đơn vị khẩu phần """
    serving_grams: float | None | Unset = UNSET
    """ Số gram mỗi khẩu phần """
    serving_step: float | None | Unset = UNSET
    """ Bước tăng khẩu phần """
    serving_qty: float | None | Unset = UNSET
    """ Số khẩu phần """
    image_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """
    category: None | str | Unset = UNSET
    """ Nhóm phân loại """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        food_id = str(self.food_id)

        food_name: None | str
        food_name = self.food_name

        quantity_g = self.quantity_g

        sort_order = self.sort_order

        calories_per_100_g: float | None | Unset
        if isinstance(self.calories_per_100_g, Unset):
            calories_per_100_g = UNSET
        else:
            calories_per_100_g = self.calories_per_100_g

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

        serving_qty: float | None | Unset
        if isinstance(self.serving_qty, Unset):
            serving_qty = UNSET
        else:
            serving_qty = self.serving_qty

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        category: None | str | Unset
        if isinstance(self.category, Unset):
            category = UNSET
        else:
            category = self.category


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "foodId": food_id,
            "foodName": food_name,
            "quantityG": quantity_g,
            "sortOrder": sort_order,
        })
        if calories_per_100_g is not UNSET:
            field_dict["caloriesPer100g"] = calories_per_100_g
        if serving_unit is not UNSET:
            field_dict["servingUnit"] = serving_unit
        if serving_grams is not UNSET:
            field_dict["servingGrams"] = serving_grams
        if serving_step is not UNSET:
            field_dict["servingStep"] = serving_step
        if serving_qty is not UNSET:
            field_dict["servingQty"] = serving_qty
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url
        if category is not UNSET:
            field_dict["category"] = category

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        food_id = UUID(d.pop("foodId"))




        def _parse_food_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        food_name = _parse_food_name(d.pop("foodName"))


        quantity_g = d.pop("quantityG")

        sort_order = d.pop("sortOrder")

        def _parse_calories_per_100_g(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        calories_per_100_g = _parse_calories_per_100_g(d.pop("caloriesPer100g", UNSET))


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


        def _parse_serving_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        serving_qty = _parse_serving_qty(d.pop("servingQty", UNSET))


        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))


        def _parse_category(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category = _parse_category(d.pop("category", UNSET))


        meal_plan_day_meal_item_dto = cls(
            id=id,
            food_id=food_id,
            food_name=food_name,
            quantity_g=quantity_g,
            sort_order=sort_order,
            calories_per_100_g=calories_per_100_g,
            serving_unit=serving_unit,
            serving_grams=serving_grams,
            serving_step=serving_step,
            serving_qty=serving_qty,
            image_url=image_url,
            category=category,
        )

        return meal_plan_day_meal_item_dto

