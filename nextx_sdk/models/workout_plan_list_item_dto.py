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






T = TypeVar("T", bound="WorkoutPlanListItemDto")



@_attrs_define
class WorkoutPlanListItemDto:
    

    id: UUID
    """ Id bản ghi """
    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    name: None | str
    """ Tên """
    start_date: datetime.date
    """ Ngày bắt đầu """
    status: None | str
    """ Trạng thái """
    approval_status: None | str
    """ Trạng thái duyệt """
    cycle_days: int
    """ Độ dài một vòng lịch tập, theo ngày """
    day_count: int
    """ Số ngày đã soạn """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    is_online: bool
    """ `true` khi là giáo án tập trực tuyến """
    run_by_session: bool
    """ `true` khi mở bài kế tiếp ngay sau khi tập xong bài trước """
    member_name: None | str | Unset = UNSET
    """ Tên hội viên """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    description: None | str | Unset = UNSET
    """ Mô tả """
    goal: None | str | Unset = UNSET
    """ Mục tiêu """
    level: None | str | Unset = UNSET
    """ Trình độ """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """
    image_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """
    access_until: datetime.date | None | Unset = UNSET
    """ Ngày cuối hội viên còn mở được giáo án, `null` là không đặt hạn """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        gym_profile_id = str(self.gym_profile_id)

        name: None | str
        name = self.name

        start_date = self.start_date.isoformat()

        status: None | str
        status = self.status

        approval_status: None | str
        approval_status = self.approval_status

        cycle_days = self.cycle_days

        day_count = self.day_count

        created_at = self.created_at.isoformat()

        is_online = self.is_online

        run_by_session = self.run_by_session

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

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        access_until: None | str | Unset
        if isinstance(self.access_until, Unset):
            access_until = UNSET
        elif isinstance(self.access_until, datetime.date):
            access_until = self.access_until.isoformat()
        else:
            access_until = self.access_until


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "gymProfileId": gym_profile_id,
            "name": name,
            "startDate": start_date,
            "status": status,
            "approvalStatus": approval_status,
            "cycleDays": cycle_days,
            "dayCount": day_count,
            "createdAt": created_at,
            "isOnline": is_online,
            "runBySession": run_by_session,
        })
        if member_name is not UNSET:
            field_dict["memberName"] = member_name
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if description is not UNSET:
            field_dict["description"] = description
        if goal is not UNSET:
            field_dict["goal"] = goal
        if level is not UNSET:
            field_dict["level"] = level
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url
        if access_until is not UNSET:
            field_dict["accessUntil"] = access_until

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


        start_date = datetime.date.fromisoformat(d.pop("startDate"))




        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        def _parse_approval_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        approval_status = _parse_approval_status(d.pop("approvalStatus"))


        cycle_days = d.pop("cycleDays")

        day_count = d.pop("dayCount")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        is_online = d.pop("isOnline")

        run_by_session = d.pop("runBySession")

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


        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))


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


        workout_plan_list_item_dto = cls(
            id=id,
            gym_profile_id=gym_profile_id,
            name=name,
            start_date=start_date,
            status=status,
            approval_status=approval_status,
            cycle_days=cycle_days,
            day_count=day_count,
            created_at=created_at,
            is_online=is_online,
            run_by_session=run_by_session,
            member_name=member_name,
            member_code=member_code,
            description=description,
            goal=goal,
            level=level,
            end_date=end_date,
            image_url=image_url,
            access_until=access_until,
        )

        return workout_plan_list_item_dto

