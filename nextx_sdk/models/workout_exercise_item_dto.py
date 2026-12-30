from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="WorkoutExerciseItemDto")



@_attrs_define
class WorkoutExerciseItemDto:
    

    id: UUID
    """ Id bản ghi """
    exercise_id: UUID
    """ Id bài tập """
    exercise_name: None | str
    """ Tên bài tập """
    day_number: int
    """ Ngày thứ mấy trong giáo án hoặc thực đơn """
    sort_order: int
    """ Thứ tự hiển thị """
    sets: int | None | Unset = UNSET
    """ Số hiệp """
    reps: int | None | Unset = UNSET
    """ Số lần mỗi hiệp """
    weight_kg: float | None | Unset = UNSET
    """ Mức tạ, kg """
    duration_sec: int | None | Unset = UNSET
    """ Thời lượng, giây """
    rest_sec: int | None | Unset = UNSET
    """ Nghỉ giữa hiệp, giây """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    reps_min: int | None | Unset = UNSET
    """ Số lần tối thiểu """
    reps_max: int | None | Unset = UNSET
    """ Số lần tối đa """
    rpe: float | None | Unset = UNSET
    """ Mức gắng sức, 1 đến 10 """
    intensity_pct: int | None | Unset = UNSET
    """ Cường độ, % """
    distance_m: int | None | Unset = UNSET
    """ Quãng đường, mét """
    incline_pct: float | None | Unset = UNSET
    """ Độ dốc, % """
    hr_zone: int | None | Unset = UNSET
    """ Vùng nhịp tim cần giữ """
    muscle_groups: list[str] | None | Unset = UNSET
    """ Các nhóm cơ """
    equipment: None | str | Unset = UNSET
    """ Dụng cụ """
    thumbnail_url: None | str | Unset = UNSET
    """ Ảnh thu nhỏ """
    section: None | str | Unset = UNSET
    """ Phần của buổi tập: `WARMUP`, `ACTIVATION`, `SKILL`, `RESISTANCE`, `COOLDOWN` """
    function_name: None | str | Unset = UNSET
    """ Vai trò của bài trong buổi tập """
    tempo: None | str | Unset = UNSET
    """ Nhịp động tác, ví dụ `2-0-1-0` """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        exercise_id = str(self.exercise_id)

        exercise_name: None | str
        exercise_name = self.exercise_name

        day_number = self.day_number

        sort_order = self.sort_order

        sets: int | None | Unset
        if isinstance(self.sets, Unset):
            sets = UNSET
        else:
            sets = self.sets

        reps: int | None | Unset
        if isinstance(self.reps, Unset):
            reps = UNSET
        else:
            reps = self.reps

        weight_kg: float | None | Unset
        if isinstance(self.weight_kg, Unset):
            weight_kg = UNSET
        else:
            weight_kg = self.weight_kg

        duration_sec: int | None | Unset
        if isinstance(self.duration_sec, Unset):
            duration_sec = UNSET
        else:
            duration_sec = self.duration_sec

        rest_sec: int | None | Unset
        if isinstance(self.rest_sec, Unset):
            rest_sec = UNSET
        else:
            rest_sec = self.rest_sec

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        reps_min: int | None | Unset
        if isinstance(self.reps_min, Unset):
            reps_min = UNSET
        else:
            reps_min = self.reps_min

        reps_max: int | None | Unset
        if isinstance(self.reps_max, Unset):
            reps_max = UNSET
        else:
            reps_max = self.reps_max

        rpe: float | None | Unset
        if isinstance(self.rpe, Unset):
            rpe = UNSET
        else:
            rpe = self.rpe

        intensity_pct: int | None | Unset
        if isinstance(self.intensity_pct, Unset):
            intensity_pct = UNSET
        else:
            intensity_pct = self.intensity_pct

        distance_m: int | None | Unset
        if isinstance(self.distance_m, Unset):
            distance_m = UNSET
        else:
            distance_m = self.distance_m

        incline_pct: float | None | Unset
        if isinstance(self.incline_pct, Unset):
            incline_pct = UNSET
        else:
            incline_pct = self.incline_pct

        hr_zone: int | None | Unset
        if isinstance(self.hr_zone, Unset):
            hr_zone = UNSET
        else:
            hr_zone = self.hr_zone

        muscle_groups: list[str] | None | Unset
        if isinstance(self.muscle_groups, Unset):
            muscle_groups = UNSET
        elif isinstance(self.muscle_groups, list):
            muscle_groups = self.muscle_groups


        else:
            muscle_groups = self.muscle_groups

        equipment: None | str | Unset
        if isinstance(self.equipment, Unset):
            equipment = UNSET
        else:
            equipment = self.equipment

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
            thumbnail_url = self.thumbnail_url

        section: None | str | Unset
        if isinstance(self.section, Unset):
            section = UNSET
        else:
            section = self.section

        function_name: None | str | Unset
        if isinstance(self.function_name, Unset):
            function_name = UNSET
        else:
            function_name = self.function_name

        tempo: None | str | Unset
        if isinstance(self.tempo, Unset):
            tempo = UNSET
        else:
            tempo = self.tempo


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "exerciseId": exercise_id,
            "exerciseName": exercise_name,
            "dayNumber": day_number,
            "sortOrder": sort_order,
        })
        if sets is not UNSET:
            field_dict["sets"] = sets
        if reps is not UNSET:
            field_dict["reps"] = reps
        if weight_kg is not UNSET:
            field_dict["weightKg"] = weight_kg
        if duration_sec is not UNSET:
            field_dict["durationSec"] = duration_sec
        if rest_sec is not UNSET:
            field_dict["restSec"] = rest_sec
        if notes is not UNSET:
            field_dict["notes"] = notes
        if reps_min is not UNSET:
            field_dict["repsMin"] = reps_min
        if reps_max is not UNSET:
            field_dict["repsMax"] = reps_max
        if rpe is not UNSET:
            field_dict["rpe"] = rpe
        if intensity_pct is not UNSET:
            field_dict["intensityPct"] = intensity_pct
        if distance_m is not UNSET:
            field_dict["distanceM"] = distance_m
        if incline_pct is not UNSET:
            field_dict["inclinePct"] = incline_pct
        if hr_zone is not UNSET:
            field_dict["hrZone"] = hr_zone
        if muscle_groups is not UNSET:
            field_dict["muscleGroups"] = muscle_groups
        if equipment is not UNSET:
            field_dict["equipment"] = equipment
        if thumbnail_url is not UNSET:
            field_dict["thumbnailUrl"] = thumbnail_url
        if section is not UNSET:
            field_dict["section"] = section
        if function_name is not UNSET:
            field_dict["functionName"] = function_name
        if tempo is not UNSET:
            field_dict["tempo"] = tempo

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        exercise_id = UUID(d.pop("exerciseId"))




        def _parse_exercise_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        exercise_name = _parse_exercise_name(d.pop("exerciseName"))


        day_number = d.pop("dayNumber")

        sort_order = d.pop("sortOrder")

        def _parse_sets(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        sets = _parse_sets(d.pop("sets", UNSET))


        def _parse_reps(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reps = _parse_reps(d.pop("reps", UNSET))


        def _parse_weight_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        weight_kg = _parse_weight_kg(d.pop("weightKg", UNSET))


        def _parse_duration_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_sec = _parse_duration_sec(d.pop("durationSec", UNSET))


        def _parse_rest_sec(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rest_sec = _parse_rest_sec(d.pop("restSec", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_reps_min(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reps_min = _parse_reps_min(d.pop("repsMin", UNSET))


        def _parse_reps_max(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reps_max = _parse_reps_max(d.pop("repsMax", UNSET))


        def _parse_rpe(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rpe = _parse_rpe(d.pop("rpe", UNSET))


        def _parse_intensity_pct(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        intensity_pct = _parse_intensity_pct(d.pop("intensityPct", UNSET))


        def _parse_distance_m(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        distance_m = _parse_distance_m(d.pop("distanceM", UNSET))


        def _parse_incline_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        incline_pct = _parse_incline_pct(d.pop("inclinePct", UNSET))


        def _parse_hr_zone(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        hr_zone = _parse_hr_zone(d.pop("hrZone", UNSET))


        def _parse_muscle_groups(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                muscle_groups_type_0 = cast(list[str], data)

                return muscle_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        muscle_groups = _parse_muscle_groups(d.pop("muscleGroups", UNSET))


        def _parse_equipment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        equipment = _parse_equipment(d.pop("equipment", UNSET))


        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnailUrl", UNSET))


        def _parse_section(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        section = _parse_section(d.pop("section", UNSET))


        def _parse_function_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        function_name = _parse_function_name(d.pop("functionName", UNSET))


        def _parse_tempo(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tempo = _parse_tempo(d.pop("tempo", UNSET))


        workout_exercise_item_dto = cls(
            id=id,
            exercise_id=exercise_id,
            exercise_name=exercise_name,
            day_number=day_number,
            sort_order=sort_order,
            sets=sets,
            reps=reps,
            weight_kg=weight_kg,
            duration_sec=duration_sec,
            rest_sec=rest_sec,
            notes=notes,
            reps_min=reps_min,
            reps_max=reps_max,
            rpe=rpe,
            intensity_pct=intensity_pct,
            distance_m=distance_m,
            incline_pct=incline_pct,
            hr_zone=hr_zone,
            muscle_groups=muscle_groups,
            equipment=equipment,
            thumbnail_url=thumbnail_url,
            section=section,
            function_name=function_name,
            tempo=tempo,
        )

        return workout_exercise_item_dto

