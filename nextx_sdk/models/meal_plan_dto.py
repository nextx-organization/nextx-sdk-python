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
  from ..models.meal_plan_day_dto import MealPlanDayDto





T = TypeVar("T", bound="MealPlanDto")



@_attrs_define
class MealPlanDto:
    

    id: UUID
    """ Id bản ghi """
    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    name: None | str
    """ Tên """
    days: list[MealPlanDayDto] | None
    """ Thực đơn từng ngày """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    description: None | str | Unset = UNSET
    """ Mô tả """
    goal: None | str | Unset = UNSET
    """ Mục tiêu """
    image_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """
    start_date: datetime.date | None | Unset = UNSET
    """ Ngày bắt đầu """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """
    duration_days: int | None | Unset = UNSET
    """ Thời hạn, ngày """
    pt_profile_id: None | Unset | UUID = UNSET
    """ Id huấn luyện viên """





    def to_dict(self) -> dict[str, Any]:
        from ..models.meal_plan_day_dto import MealPlanDayDto # noqa: PLC0415
        id = str(self.id)

        gym_profile_id = str(self.gym_profile_id)

        name: None | str
        name = self.name

        days: list[dict[str, Any]] | None
        if isinstance(self.days, list):
            days = []
            for days_type_0_item_data in self.days:
                days_type_0_item = days_type_0_item_data.to_dict()
                days.append(days_type_0_item)


        else:
            days = self.days

        created_at = self.created_at.isoformat()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        goal: None | str | Unset
        if isinstance(self.goal, Unset):
            goal = UNSET
        else:
            goal = self.goal

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = self.start_date.isoformat()
        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        duration_days: int | None | Unset
        if isinstance(self.duration_days, Unset):
            duration_days = UNSET
        else:
            duration_days = self.duration_days

        pt_profile_id: None | str | Unset
        if isinstance(self.pt_profile_id, Unset):
            pt_profile_id = UNSET
        elif isinstance(self.pt_profile_id, UUID):
            pt_profile_id = str(self.pt_profile_id)
        else:
            pt_profile_id = self.pt_profile_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "gymProfileId": gym_profile_id,
            "name": name,
            "days": days,
            "createdAt": created_at,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if goal is not UNSET:
            field_dict["goal"] = goal
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if duration_days is not UNSET:
            field_dict["durationDays"] = duration_days
        if pt_profile_id is not UNSET:
            field_dict["ptProfileId"] = pt_profile_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.meal_plan_day_dto import MealPlanDayDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        gym_profile_id = UUID(d.pop("gymProfileId"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_days(data: object) -> list[MealPlanDayDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                days_type_0 = []
                _days_type_0 = data
                for days_type_0_item_data in (_days_type_0):
                    days_type_0_item = MealPlanDayDto.from_dict(days_type_0_item_data)



                    days_type_0.append(days_type_0_item)

                return days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MealPlanDayDto] | None, data)

        days = _parse_days(d.pop("days"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_goal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        goal = _parse_goal(d.pop("goal", UNSET))


        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))


        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)



                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))


        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)



                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))


        def _parse_duration_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_days = _parse_duration_days(d.pop("durationDays", UNSET))


        def _parse_pt_profile_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                pt_profile_id_type_0 = UUID(data)



                return pt_profile_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        pt_profile_id = _parse_pt_profile_id(d.pop("ptProfileId", UNSET))


        meal_plan_dto = cls(
            id=id,
            gym_profile_id=gym_profile_id,
            name=name,
            days=days,
            created_at=created_at,
            description=description,
            goal=goal,
            image_url=image_url,
            start_date=start_date,
            end_date=end_date,
            duration_days=duration_days,
            pt_profile_id=pt_profile_id,
        )

        return meal_plan_dto

