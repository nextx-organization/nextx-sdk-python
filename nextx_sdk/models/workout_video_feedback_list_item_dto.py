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






T = TypeVar("T", bound="WorkoutVideoFeedbackListItemDto")



@_attrs_define
class WorkoutVideoFeedbackListItemDto:
    

    id: UUID
    """ Id bản ghi """
    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    plan_id: UUID
    """ Id giáo án """
    plan_name: None | str
    """ Tên giáo án """
    day_number: int
    """ Ngày thứ mấy trong giáo án hoặc thực đơn """
    rating: int
    """ Đánh giá """
    updated_at: datetime.datetime
    """ Thời điểm cập nhật gần nhất """
    member_name: None | str | Unset = UNSET
    """ Tên hội viên """
    member_code: None | str | Unset = UNSET
    """ Mã hội viên """
    comment: None | str | Unset = UNSET
    """ Nhận xét """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        gym_profile_id = str(self.gym_profile_id)

        plan_id = str(self.plan_id)

        plan_name: None | str
        plan_name = self.plan_name

        day_number = self.day_number

        rating = self.rating

        updated_at = self.updated_at.isoformat()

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

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "gymProfileId": gym_profile_id,
            "planId": plan_id,
            "planName": plan_name,
            "dayNumber": day_number,
            "rating": rating,
            "updatedAt": updated_at,
        })
        if member_name is not UNSET:
            field_dict["memberName"] = member_name
        if member_code is not UNSET:
            field_dict["memberCode"] = member_code
        if comment is not UNSET:
            field_dict["comment"] = comment

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        gym_profile_id = UUID(d.pop("gymProfileId"))




        plan_id = UUID(d.pop("planId"))




        def _parse_plan_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        plan_name = _parse_plan_name(d.pop("planName"))


        day_number = d.pop("dayNumber")

        rating = d.pop("rating")

        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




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


        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))


        workout_video_feedback_list_item_dto = cls(
            id=id,
            gym_profile_id=gym_profile_id,
            plan_id=plan_id,
            plan_name=plan_name,
            day_number=day_number,
            rating=rating,
            updated_at=updated_at,
            member_name=member_name,
            member_code=member_code,
            comment=comment,
        )

        return workout_video_feedback_list_item_dto

