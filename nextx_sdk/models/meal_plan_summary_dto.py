from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.meal_plan_summary_dto_status import check_meal_plan_summary_dto_status
from ..models.meal_plan_summary_dto_status import MealPlanSummaryDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="MealPlanSummaryDto")



@_attrs_define
class MealPlanSummaryDto:
    

    id: UUID
    """ Id bản ghi """
    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    name: None | str
    """ Tên """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    status: MealPlanSummaryDtoStatus
    """ Trạng thái """
    day_count: int
    """ Số ngày đã soạn """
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
    member_name: None | str | Unset = UNSET
    """ Tên hội viên """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        gym_profile_id = str(self.gym_profile_id)

        name: None | str
        name = self.name

        created_at = self.created_at.isoformat()

        status: str = self.status

        day_count = self.day_count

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

        member_name: None | str | Unset
        if isinstance(self.member_name, Unset):
            member_name = UNSET
        else:
            member_name = self.member_name

        member_code: None | str | Unset
        if isinstance(self.member_code, Unset):
            member_code = UNSET
        else:
            member_code = self.member_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "gymProfileId": gym_profile_id,
            "name": name,
            "createdAt": created_at,
            "status": status,
            "dayCount": day_count,
        })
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
        if member_name is not UNSET:
            field_dict["memberName"] = member_name
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        gym_profile_id = UUID(d.pop("gymProfileId"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        status = check_meal_plan_summary_dto_status(d.pop("status"))




        day_count = d.pop("dayCount")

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


        def _parse_member_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_name = _parse_member_name(d.pop("memberName", UNSET))


        def _parse_member_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        member_code = _parse_member_code(d.pop("memberCode", UNSET))


        meal_plan_summary_dto = cls(
            id=id,
            gym_profile_id=gym_profile_id,
            name=name,
            created_at=created_at,
            status=status,
            day_count=day_count,
            goal=goal,
            image_url=image_url,
            start_date=start_date,
            end_date=end_date,
            duration_days=duration_days,
            member_name=member_name,
            member_code=member_code,
        )

        return meal_plan_summary_dto

