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
  from ..models.key_result_dto import KeyResultDto





T = TypeVar("T", bound="ObjectiveDto")



@_attrs_define
class ObjectiveDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    description: None | str | Unset = UNSET
    """ Mô tả """
    owner_id: UUID | Unset = UNSET
    """ Id người phụ trách """
    level: None | str | Unset = UNSET
    """ Cấp mục tiêu: `company` công ty, `department` phòng ban, `individual` cá nhân """
    parent_objective_id: None | Unset | UUID = UNSET
    """ Id mục tiêu cha """
    department_id: None | Unset | UUID = UNSET
    """ Id phòng ban """
    quarter: int | Unset = UNSET
    """ Quý, 1 đến 4 """
    year: int | Unset = UNSET
    """ Năm """
    progress: int | Unset = UNSET
    """ Tiến độ, % """
    is_at_risk: bool | Unset = UNSET
    """ `true` khi đang chậm so với tiến độ """
    expected_progress: int | Unset = UNSET
    """ Tiến độ cần đạt tới hôm nay, % """
    pace_status: None | str | Unset = UNSET
    """ So với tiến độ: `on_track` đúng tiến độ, `behind` chậm, `upcoming` chưa tới kỳ, `closed` đã hết kỳ,
    `no_key_results` chưa có kết quả then chốt """
    key_results: list[KeyResultDto] | None | Unset = UNSET
    """ Các kết quả then chốt """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """





    def to_dict(self) -> dict[str, Any]:
        from ..models.key_result_dto import KeyResultDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        owner_id: str | Unset = UNSET
        if not isinstance(self.owner_id, Unset):
            owner_id = str(self.owner_id)

        level: None | str | Unset
        if isinstance(self.level, Unset):
            level = UNSET
        else:
            level = self.level

        parent_objective_id: None | str | Unset
        if isinstance(self.parent_objective_id, Unset):
            parent_objective_id = UNSET
        elif isinstance(self.parent_objective_id, UUID):
            parent_objective_id = str(self.parent_objective_id)
        else:
            parent_objective_id = self.parent_objective_id

        department_id: None | str | Unset
        if isinstance(self.department_id, Unset):
            department_id = UNSET
        elif isinstance(self.department_id, UUID):
            department_id = str(self.department_id)
        else:
            department_id = self.department_id

        quarter = self.quarter

        year = self.year

        progress = self.progress

        is_at_risk = self.is_at_risk

        expected_progress = self.expected_progress

        pace_status: None | str | Unset
        if isinstance(self.pace_status, Unset):
            pace_status = UNSET
        else:
            pace_status = self.pace_status

        key_results: list[dict[str, Any]] | None | Unset
        if isinstance(self.key_results, Unset):
            key_results = UNSET
        elif isinstance(self.key_results, list):
            key_results = []
            for key_results_type_0_item_data in self.key_results:
                key_results_type_0_item = key_results_type_0_item_data.to_dict()
                key_results.append(key_results_type_0_item)


        else:
            key_results = self.key_results

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if level is not UNSET:
            field_dict["level"] = level
        if parent_objective_id is not UNSET:
            field_dict["parentObjectiveId"] = parent_objective_id
        if department_id is not UNSET:
            field_dict["departmentId"] = department_id
        if quarter is not UNSET:
            field_dict["quarter"] = quarter
        if year is not UNSET:
            field_dict["year"] = year
        if progress is not UNSET:
            field_dict["progress"] = progress
        if is_at_risk is not UNSET:
            field_dict["isAtRisk"] = is_at_risk
        if expected_progress is not UNSET:
            field_dict["expectedProgress"] = expected_progress
        if pace_status is not UNSET:
            field_dict["paceStatus"] = pace_status
        if key_results is not UNSET:
            field_dict["keyResults"] = key_results
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.key_result_dto import KeyResultDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        _owner_id = d.pop("ownerId", UNSET)
        owner_id: UUID | Unset
        if isinstance(_owner_id,  Unset):
            owner_id = UNSET
        else:
            owner_id = UUID(_owner_id)




        def _parse_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        level = _parse_level(d.pop("level", UNSET))


        def _parse_parent_objective_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_objective_id_type_0 = UUID(data)



                return parent_objective_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        parent_objective_id = _parse_parent_objective_id(d.pop("parentObjectiveId", UNSET))


        def _parse_department_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                department_id_type_0 = UUID(data)



                return department_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        department_id = _parse_department_id(d.pop("departmentId", UNSET))


        quarter = d.pop("quarter", UNSET)

        year = d.pop("year", UNSET)

        progress = d.pop("progress", UNSET)

        is_at_risk = d.pop("isAtRisk", UNSET)

        expected_progress = d.pop("expectedProgress", UNSET)

        def _parse_pace_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        pace_status = _parse_pace_status(d.pop("paceStatus", UNSET))


        def _parse_key_results(data: object) -> list[KeyResultDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                key_results_type_0 = []
                _key_results_type_0 = data
                for key_results_type_0_item_data in (_key_results_type_0):
                    key_results_type_0_item = KeyResultDto.from_dict(key_results_type_0_item_data)



                    key_results_type_0.append(key_results_type_0_item)

                return key_results_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[KeyResultDto] | None | Unset, data)

        key_results = _parse_key_results(d.pop("keyResults", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        objective_dto = cls(
            id=id,
            name=name,
            description=description,
            owner_id=owner_id,
            level=level,
            parent_objective_id=parent_objective_id,
            department_id=department_id,
            quarter=quarter,
            year=year,
            progress=progress,
            is_at_risk=is_at_risk,
            expected_progress=expected_progress,
            pace_status=pace_status,
            key_results=key_results,
            created_at=created_at,
            updated_at=updated_at,
        )

        return objective_dto

