from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.meal_plan_day_meal_dto import MealPlanDayMealDto





T = TypeVar("T", bound="MealPlanDayDto")



@_attrs_define
class MealPlanDayDto:
    

    id: UUID
    """ Id bản ghi """
    day_number: int
    """ Ngày thứ mấy trong giáo án hoặc thực đơn """
    meals: list[MealPlanDayMealDto] | None
    """ Các bữa ăn """
    label: None | str | Unset = UNSET
    """ Nhãn hiển thị """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    date: datetime.date | None | Unset = UNSET
    """ Ngày """





    def to_dict(self) -> dict[str, Any]:
        from ..models.meal_plan_day_meal_dto import MealPlanDayMealDto # noqa: PLC0415
        id = str(self.id)

        day_number = self.day_number

        meals: list[dict[str, Any]] | None
        if isinstance(self.meals, list):
            meals = []
            for meals_type_0_item_data in self.meals:
                meals_type_0_item = meals_type_0_item_data.to_dict()
                meals.append(meals_type_0_item)


        else:
            meals = self.meals

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        date: None | str | Unset
        if isinstance(self.date, Unset):
            date = UNSET
        elif isinstance(self.date, datetime.date):
            date = self.date.isoformat()
        else:
            date = self.date


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "dayNumber": day_number,
            "meals": meals,
        })
        if label is not UNSET:
            field_dict["label"] = label
        if notes is not UNSET:
            field_dict["notes"] = notes
        if date is not UNSET:
            field_dict["date"] = date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.meal_plan_day_meal_dto import MealPlanDayMealDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        day_number = d.pop("dayNumber")

        def _parse_meals(data: object) -> list[MealPlanDayMealDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                meals_type_0 = []
                _meals_type_0 = data
                for meals_type_0_item_data in (_meals_type_0):
                    meals_type_0_item = MealPlanDayMealDto.from_dict(meals_type_0_item_data)



                    meals_type_0.append(meals_type_0_item)

                return meals_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MealPlanDayMealDto] | None, data)

        meals = _parse_meals(d.pop("meals"))


        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                date_type_0 = datetime.date.fromisoformat(data)



                return date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        date = _parse_date(d.pop("date", UNSET))


        meal_plan_day_dto = cls(
            id=id,
            day_number=day_number,
            meals=meals,
            label=label,
            notes=notes,
            date=date,
        )

        return meal_plan_day_dto

