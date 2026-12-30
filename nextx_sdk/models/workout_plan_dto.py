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
  from ..models.workout_day_kcal_dto import WorkoutDayKcalDto
  from ..models.workout_exercise_item_dto import WorkoutExerciseItemDto
  from ..models.workout_schedule_item_dto import WorkoutScheduleItemDto





T = TypeVar("T", bound="WorkoutPlanDto")



@_attrs_define
class WorkoutPlanDto:
    

    id: UUID
    """ Id bản ghi """
    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    name: None | str
    """ Tên """
    start_date: datetime.date
    """ Ngày bắt đầu """
    assigned_by: UUID
    """ Id người giao giáo án """
    status: None | str
    """ Trạng thái """
    exercises: list[WorkoutExerciseItemDto] | None
    """ Các bài tập """
    schedule: list[WorkoutScheduleItemDto] | None
    """ Lịch từng ngày """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    cycle_days: int
    """ Độ dài một vòng lịch tập, theo ngày """
    approval_status: None | str
    """ Trạng thái duyệt """
    lock_by_progress: bool
    """ `true` khi phải tập xong ngày trước mới mở ngày sau """
    is_online: bool
    """ `true` khi là giáo án tập trực tuyến """
    run_by_session: bool
    """ `true` khi mở bài kế tiếp ngay sau khi tập xong bài trước """
    template_id: None | Unset | UUID = UNSET
    """ Id giáo án mẫu """
    description: None | str | Unset = UNSET
    """ Mô tả """
    goal: None | str | Unset = UNSET
    """ Mục tiêu """
    level: None | str | Unset = UNSET
    """ Trình độ """
    end_date: datetime.date | None | Unset = UNSET
    """ Ngày kết thúc """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    supersedes_plan_id: None | Unset | UUID = UNSET
    """ Id giáo án cũ mà giáo án này thay thế """
    image_key: None | str | Unset = UNSET
    """ Khoá ảnh """
    image_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh """
    intro_video_url: None | str | Unset = UNSET
    """ Đường dẫn video giới thiệu """
    day_kcals: list[WorkoutDayKcalDto] | None | Unset = UNSET
    """ Kcal ước tính theo từng ngày """
    goal_text: None | str | Unset = UNSET
    """ Mục tiêu tự nhập """
    access_until: datetime.date | None | Unset = UNSET
    """ Ngày cuối hội viên còn mở được giáo án, `null` là không đặt hạn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.workout_day_kcal_dto import WorkoutDayKcalDto # noqa: PLC0415
        from ..models.workout_exercise_item_dto import WorkoutExerciseItemDto # noqa: PLC0415
        from ..models.workout_schedule_item_dto import WorkoutScheduleItemDto # noqa: PLC0415
        id = str(self.id)

        gym_profile_id = str(self.gym_profile_id)

        name: None | str
        name = self.name

        start_date = self.start_date.isoformat()

        assigned_by = str(self.assigned_by)

        status: None | str
        status = self.status

        exercises: list[dict[str, Any]] | None
        if isinstance(self.exercises, list):
            exercises = []
            for exercises_type_0_item_data in self.exercises:
                exercises_type_0_item = exercises_type_0_item_data.to_dict()
                exercises.append(exercises_type_0_item)


        else:
            exercises = self.exercises

        schedule: list[dict[str, Any]] | None
        if isinstance(self.schedule, list):
            schedule = []
            for schedule_type_0_item_data in self.schedule:
                schedule_type_0_item = schedule_type_0_item_data.to_dict()
                schedule.append(schedule_type_0_item)


        else:
            schedule = self.schedule

        created_at = self.created_at.isoformat()

        cycle_days = self.cycle_days

        approval_status: None | str
        approval_status = self.approval_status

        lock_by_progress = self.lock_by_progress

        is_online = self.is_online

        run_by_session = self.run_by_session

        template_id: None | str | Unset
        if isinstance(self.template_id, Unset):
            template_id = UNSET
        elif isinstance(self.template_id, UUID):
            template_id = str(self.template_id)
        else:
            template_id = self.template_id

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

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        supersedes_plan_id: None | str | Unset
        if isinstance(self.supersedes_plan_id, Unset):
            supersedes_plan_id = UNSET
        elif isinstance(self.supersedes_plan_id, UUID):
            supersedes_plan_id = str(self.supersedes_plan_id)
        else:
            supersedes_plan_id = self.supersedes_plan_id

        image_key: None | str | Unset
        if isinstance(self.image_key, Unset):
            image_key = UNSET
        else:
            image_key = self.image_key

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        intro_video_url: None | str | Unset
        if isinstance(self.intro_video_url, Unset):
            intro_video_url = UNSET
        else:
            intro_video_url = self.intro_video_url

        day_kcals: list[dict[str, Any]] | None | Unset
        if isinstance(self.day_kcals, Unset):
            day_kcals = UNSET
        elif isinstance(self.day_kcals, list):
            day_kcals = []
            for day_kcals_type_0_item_data in self.day_kcals:
                day_kcals_type_0_item = day_kcals_type_0_item_data.to_dict()
                day_kcals.append(day_kcals_type_0_item)


        else:
            day_kcals = self.day_kcals

        goal_text: None | str | Unset
        if isinstance(self.goal_text, Unset):
            goal_text = UNSET
        else:
            goal_text = self.goal_text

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
            "assignedBy": assigned_by,
            "status": status,
            "exercises": exercises,
            "schedule": schedule,
            "createdAt": created_at,
            "cycleDays": cycle_days,
            "approvalStatus": approval_status,
            "lockByProgress": lock_by_progress,
            "isOnline": is_online,
            "runBySession": run_by_session,
        })
        if template_id is not UNSET:
            field_dict["templateId"] = template_id
        if description is not UNSET:
            field_dict["description"] = description
        if goal is not UNSET:
            field_dict["goal"] = goal
        if level is not UNSET:
            field_dict["level"] = level
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if notes is not UNSET:
            field_dict["notes"] = notes
        if supersedes_plan_id is not UNSET:
            field_dict["supersedesPlanId"] = supersedes_plan_id
        if image_key is not UNSET:
            field_dict["imageKey"] = image_key
        if image_url is not UNSET:
            field_dict["imageUrl"] = image_url
        if intro_video_url is not UNSET:
            field_dict["introVideoUrl"] = intro_video_url
        if day_kcals is not UNSET:
            field_dict["dayKcals"] = day_kcals
        if goal_text is not UNSET:
            field_dict["goalText"] = goal_text
        if access_until is not UNSET:
            field_dict["accessUntil"] = access_until

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workout_day_kcal_dto import WorkoutDayKcalDto # noqa: PLC0415
        from ..models.workout_exercise_item_dto import WorkoutExerciseItemDto # noqa: PLC0415
        from ..models.workout_schedule_item_dto import WorkoutScheduleItemDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        gym_profile_id = UUID(d.pop("gymProfileId"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        start_date = datetime.date.fromisoformat(d.pop("startDate"))




        assigned_by = UUID(d.pop("assignedBy"))




        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        def _parse_exercises(data: object) -> list[WorkoutExerciseItemDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exercises_type_0 = []
                _exercises_type_0 = data
                for exercises_type_0_item_data in (_exercises_type_0):
                    exercises_type_0_item = WorkoutExerciseItemDto.from_dict(exercises_type_0_item_data)



                    exercises_type_0.append(exercises_type_0_item)

                return exercises_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WorkoutExerciseItemDto] | None, data)

        exercises = _parse_exercises(d.pop("exercises"))


        def _parse_schedule(data: object) -> list[WorkoutScheduleItemDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                schedule_type_0 = []
                _schedule_type_0 = data
                for schedule_type_0_item_data in (_schedule_type_0):
                    schedule_type_0_item = WorkoutScheduleItemDto.from_dict(schedule_type_0_item_data)



                    schedule_type_0.append(schedule_type_0_item)

                return schedule_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WorkoutScheduleItemDto] | None, data)

        schedule = _parse_schedule(d.pop("schedule"))


        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        cycle_days = d.pop("cycleDays")

        def _parse_approval_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        approval_status = _parse_approval_status(d.pop("approvalStatus"))


        lock_by_progress = d.pop("lockByProgress")

        is_online = d.pop("isOnline")

        run_by_session = d.pop("runBySession")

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


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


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


        def _parse_image_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_key = _parse_image_key(d.pop("imageKey", UNSET))


        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("imageUrl", UNSET))


        def _parse_intro_video_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        intro_video_url = _parse_intro_video_url(d.pop("introVideoUrl", UNSET))


        def _parse_day_kcals(data: object) -> list[WorkoutDayKcalDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                day_kcals_type_0 = []
                _day_kcals_type_0 = data
                for day_kcals_type_0_item_data in (_day_kcals_type_0):
                    day_kcals_type_0_item = WorkoutDayKcalDto.from_dict(day_kcals_type_0_item_data)



                    day_kcals_type_0.append(day_kcals_type_0_item)

                return day_kcals_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[WorkoutDayKcalDto] | None | Unset, data)

        day_kcals = _parse_day_kcals(d.pop("dayKcals", UNSET))


        def _parse_goal_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        goal_text = _parse_goal_text(d.pop("goalText", UNSET))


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


        workout_plan_dto = cls(
            id=id,
            gym_profile_id=gym_profile_id,
            name=name,
            start_date=start_date,
            assigned_by=assigned_by,
            status=status,
            exercises=exercises,
            schedule=schedule,
            created_at=created_at,
            cycle_days=cycle_days,
            approval_status=approval_status,
            lock_by_progress=lock_by_progress,
            is_online=is_online,
            run_by_session=run_by_session,
            template_id=template_id,
            description=description,
            goal=goal,
            level=level,
            end_date=end_date,
            notes=notes,
            supersedes_plan_id=supersedes_plan_id,
            image_key=image_key,
            image_url=image_url,
            intro_video_url=intro_video_url,
            day_kcals=day_kcals,
            goal_text=goal_text,
            access_until=access_until,
        )

        return workout_plan_dto

