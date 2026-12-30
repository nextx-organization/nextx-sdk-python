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






T = TypeVar("T", bound="PersonalRecordDto")



@_attrs_define
class PersonalRecordDto:
    

    exercise_id: UUID
    """ Id bài tập """
    exercise_name: None | str
    """ Tên bài tập """
    muscle_groups: list[str] | None
    """ Các nhóm cơ """
    best_weight: float
    """ Mức tạ nặng nhất, kg """
    best_est_1_rm: float
    """ Mức tạ tối đa ước tính cho một lần nâng, kg """
    best_volume: float
    """ Khối lượng tập lớn nhất, kg """
    achieved_at: datetime.datetime
    """ Thời điểm đạt được """
    thumbnail_url: None | str | Unset = UNSET
    """ Ảnh thu nhỏ """





    def to_dict(self) -> dict[str, Any]:
        exercise_id = str(self.exercise_id)

        exercise_name: None | str
        exercise_name = self.exercise_name

        muscle_groups: list[str] | None
        if isinstance(self.muscle_groups, list):
            muscle_groups = self.muscle_groups


        else:
            muscle_groups = self.muscle_groups

        best_weight = self.best_weight

        best_est_1_rm = self.best_est_1_rm

        best_volume = self.best_volume

        achieved_at = self.achieved_at.isoformat()

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
            thumbnail_url = self.thumbnail_url


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "exerciseId": exercise_id,
            "exerciseName": exercise_name,
            "muscleGroups": muscle_groups,
            "bestWeight": best_weight,
            "bestEst1Rm": best_est_1_rm,
            "bestVolume": best_volume,
            "achievedAt": achieved_at,
        })
        if thumbnail_url is not UNSET:
            field_dict["thumbnailUrl"] = thumbnail_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exercise_id = UUID(d.pop("exerciseId"))




        def _parse_exercise_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        exercise_name = _parse_exercise_name(d.pop("exerciseName"))


        def _parse_muscle_groups(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                muscle_groups_type_0 = cast(list[str], data)

                return muscle_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        muscle_groups = _parse_muscle_groups(d.pop("muscleGroups"))


        best_weight = d.pop("bestWeight")

        best_est_1_rm = d.pop("bestEst1Rm")

        best_volume = d.pop("bestVolume")

        achieved_at = datetime.datetime.fromisoformat(d.pop("achievedAt"))




        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnailUrl", UNSET))


        personal_record_dto = cls(
            exercise_id=exercise_id,
            exercise_name=exercise_name,
            muscle_groups=muscle_groups,
            best_weight=best_weight,
            best_est_1_rm=best_est_1_rm,
            best_volume=best_volume,
            achieved_at=achieved_at,
            thumbnail_url=thumbnail_url,
        )

        return personal_record_dto

