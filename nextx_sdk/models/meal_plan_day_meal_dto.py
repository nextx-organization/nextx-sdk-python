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
  from ..models.meal_plan_day_meal_item_dto import MealPlanDayMealItemDto





T = TypeVar("T", bound="MealPlanDayMealDto")



@_attrs_define
class MealPlanDayMealDto:
    

    id: UUID
    """ Id bản ghi """
    meal_type: None | str
    """ Loại bữa ăn """
    sort_order: int
    """ Thứ tự hiển thị """
    items: list[MealPlanDayMealItemDto] | None
    """ Danh sách các dòng """
    name: None | str | Unset = UNSET
    """ Tên """
    meal_template_id: None | Unset | UUID = UNSET
    """ Id bữa ăn mẫu """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    image_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """





    def to_dict(self) -> dict[str, Any]:
        from ..models.meal_plan_day_meal_item_dto import MealPlanDayMealItemDto # noqa: PLC0415
        id = str(self.id)

        meal_type: None | str
        meal_type = self.meal_type

        sort_order = self.sort_order

        items: list[dict[str, Any]] | None
        if isinstance(self.items, list):
            items = []
            for items_type_0_item_data in self.items:
                items_type_0_item = items_type_0_item_data.to_dict()
                items.append(items_type_0_item)


        else:
            items = self.items

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        meal_template_id: None | str | Unset
        if isinstance(self.meal_template_id, Unset):
            meal_template_id = UNSET
        elif isinstance(self.meal_template_id, UUID):
            meal_template_id = str(self.meal_template_id)
        else:
            meal_template_id = self.meal_template_id

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "mealType": meal_type,
            "sortOrder": sort_order,
            "items": items,
        })
        if name is not UNSET:
            field_dict["name"] = name
        if meal_template_id is not UNSET:
            field_dict["mealTemplateId"] = meal_template_id
        if notes is not UNSET:
            field_dict["notes"] = notes
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.meal_plan_day_meal_item_dto import MealPlanDayMealItemDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_meal_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        meal_type = _parse_meal_type(d.pop("mealType"))


        sort_order = d.pop("sortOrder")

        def _parse_items(data: object) -> list[MealPlanDayMealItemDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                items_type_0 = []
                _items_type_0 = data
                for items_type_0_item_data in (_items_type_0):
                    items_type_0_item = MealPlanDayMealItemDto.from_dict(items_type_0_item_data)



                    items_type_0.append(items_type_0_item)

                return items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MealPlanDayMealItemDto] | None, data)

        items = _parse_items(d.pop("items"))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_meal_template_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                meal_template_id_type_0 = UUID(data)



                return meal_template_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        meal_template_id = _parse_meal_template_id(d.pop("mealTemplateId", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))


        meal_plan_day_meal_dto = cls(
            id=id,
            meal_type=meal_type,
            sort_order=sort_order,
            items=items,
            name=name,
            meal_template_id=meal_template_id,
            notes=notes,
            image_url=image_url,
        )

        return meal_plan_day_meal_dto

