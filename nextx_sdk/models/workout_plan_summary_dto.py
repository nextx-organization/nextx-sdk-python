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






T = TypeVar("T", bound="WorkoutPlanSummaryDto")



@_attrs_define
class WorkoutPlanSummaryDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    start_date: datetime.date
    """ Ngày bắt đầu """
    status: None | str
    """ Trạng thái """
    exercise_count: int
    """ Số bài tập """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    is_online: bool
    """ `true` khi là giáo án tập trực tuyến """
    run_by_session: bool
    """ `true` khi mở bài kế tiếp ngay sau khi tập xong bài trước """
    goal: None | str | Unset = UNSET
    """ Mục tiêu """
    level: None | str | Unset = UNSET
    """ Trình độ """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """
    supersedes_plan_id: None | Unset | UUID = UNSET
    """ Id giáo án cũ mà giáo án này thay thế """
    access_until: datetime.date | None | Unset = UNSET
    """ Ngày cuối hội viên còn mở được giáo án, `null` là không đặt hạn """
    template_id: None | Unset | UUID = UNSET
    """ Id giáo án mẫu """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name: None | str
        name = self.name

        start_date = self.start_date.isoformat()

        status: None | str
        status = self.status

        exercise_count = self.exercise_count

        created_at = self.created_at.isoformat()

        is_online = self.is_online

        run_by_session = self.run_by_session

        goal: None | str | Unset
        if isinstance(self.goal, Unset):
            goal = UNSET
        else:
            goal = self.goal

        level: None | str | Unset
        if isinstance(self.level, Unset):
            level = UNSET
        else:
            level = self.level

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = self.end_date.isoformat()
        else:
            end_date = self.end_date

        supersedes_plan_id: None | str | Unset
        if isinstance(self.supersedes_plan_id, Unset):
            supersedes_plan_id = UNSET
        elif isinstance(self.supersedes_plan_id, UUID):
            supersedes_plan_id = str(self.supersedes_plan_id)
        else:
            supersedes_plan_id = self.supersedes_plan_id

        access_until: None | str | Unset
        if isinstance(self.access_until, Unset):
            access_until = UNSET
        elif isinstance(self.access_until, datetime.date):
            access_until = self.access_until.isoformat()
        else:
            access_until = self.access_until

        template_id: None | str | Unset
        if isinstance(self.template_id, Unset):
            template_id = UNSET
        elif isinstance(self.template_id, UUID):
            template_id = str(self.template_id)
        else:
            template_id = self.template_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "startDate": start_date,
            "status": status,
            "exerciseCount": exercise_count,
            "createdAt": created_at,
            "isOnline": is_online,
            "runBySession": run_by_session,
        })
        if goal is not UNSET:
            field_dict["goal"] = goal
        if level is not UNSET:
            field_dict["level"] = level
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if supersedes_plan_id is not UNSET:
            field_dict["supersedesPlanId"] = supersedes_plan_id
        if access_until is not UNSET:
            field_dict["accessUntil"] = access_until
        if template_id is not UNSET:
            field_dict["templateId"] = template_id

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


        start_date = datetime.date.fromisoformat(d.pop("startDate"))




        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        exercise_count = d.pop("exerciseCount")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        is_online = d.pop("isOnline")

        run_by_session = d.pop("runBySession")

        def _parse_goal(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        goal = _parse_goal(d.pop("goal", UNSET))


        def _parse_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        level = _parse_level(d.pop("level", UNSET))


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


        def _parse_supersedes_plan_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                supersedes_plan_id_type_0 = UUID(data)



                return supersedes_plan_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        supersedes_plan_id = _parse_supersedes_plan_id(d.pop("supersedesPlanId", UNSET))


        def _parse_access_until(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                access_until_type_0 = datetime.date.fromisoformat(data)



                return access_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        access_until = _parse_access_until(d.pop("accessUntil", UNSET))


        def _parse_template_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                template_id_type_0 = UUID(data)



                return template_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        template_id = _parse_template_id(d.pop("templateId", UNSET))


        workout_plan_summary_dto = cls(
            id=id,
            name=name,
            start_date=start_date,
            status=status,
            exercise_count=exercise_count,
            created_at=created_at,
            is_online=is_online,
            run_by_session=run_by_session,
            goal=goal,
            level=level,
            end_date=end_date,
            supersedes_plan_id=supersedes_plan_id,
            access_until=access_until,
            template_id=template_id,
        )

        return workout_plan_summary_dto

